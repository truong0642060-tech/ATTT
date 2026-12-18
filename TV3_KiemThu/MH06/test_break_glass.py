
import unittest
from datetime import datetime, timedelta

from break_glass import (
    validate_request,
    authenticate_mfa,
    approve_request,
    grant_temporary_access,
    check_access,
    write_audit_log,
    send_security_alert,
    post_review,
    process_break_glass,
    audit_logs,
    security_alerts,
    post_reviews
)


class TestBreakGlass(unittest.TestCase):

    def setUp(self):
        audit_logs.clear()
        security_alerts.clear()
        post_reviews.clear()

        self.start = datetime(2026, 12, 18, 10, 0)

    # GROUP 1: Request validation

    def test_01_valid_request(self):
        self.assertTrue(
            validate_request("BN08", "LR-1")[0]
        )

    def test_02_missing_patient(self):
        self.assertFalse(
            validate_request("", "LR-1")[0]
        )

    def test_03_missing_reason(self):
        self.assertFalse(
            validate_request("BN08", "")[0]
        )

    def test_04_lr5_without_note(self):
        self.assertFalse(
            validate_request("BN08", "LR-5")[0]
        )

    def test_05_lr5_with_note(self):
        self.assertTrue(
            validate_request(
                "BN08", "LR-5", "Emergency support"
            )[0]
        )

    # GROUP 2: Authentication

    def test_06_primary_idp(self):
        self.assertEqual(
            authenticate_mfa(),
            (True, "MFA successful via Primary IdP")
        )

    def test_07_backup_idp(self):
        self.assertEqual(
            authenticate_mfa(
                primary_idp_available=False
            ),
            (True, "MFA successful via Backup IdP")
        )

    def test_08_both_idps_unavailable(self):
        self.assertFalse(
            authenticate_mfa(
                primary_idp_available=False,
                backup_idp_available=False
            )[0]
        )

    def test_09_mfa_timeout(self):
        self.assertFalse(
            authenticate_mfa(
                elapsed_seconds=61
            )[0]
        )

    def test_10_incorrect_mfa(self):
        self.assertFalse(
            authenticate_mfa(
                mfa_correct=False
            )[0]
        )

    def test_11_third_failed_attempt(self):
        self.assertEqual(
            authenticate_mfa(
                mfa_correct=False,
                failed_attempts=2
            ),
            (
                False,
                "Request cancelled - Locked for 15 minutes"
            )
        )

    # GROUP 3: Approval

    def test_12_valid_approval(self):
        self.assertTrue(
            approve_request(
                "BS03", "Emergency",
                "QL01", "Administration",
                approved=True
            )[0]
        )

    def test_13_self_approval(self):
        self.assertFalse(
            approve_request(
                "BS03", "Emergency",
                "BS03", "Emergency",
                approved=True
            )[0]
        )

    def test_14_same_department(self):
        self.assertFalse(
            approve_request(
                "BS03", "Emergency",
                "BS04", "Emergency",
                approved=True
            )[0]
        )

    def test_15_waiting_119_seconds(self):
        self.assertEqual(
            approve_request(
                "BS03", "Emergency",
                waiting_seconds=119
            ),
            (False, "Waiting for approval")
        )

    def test_16_waiting_120_seconds(self):
        self.assertEqual(
            approve_request(
                "BS03", "Emergency",
                waiting_seconds=120
            ),
            (
                True,
                "Post-review required within 24 hours"
            )
        )

    def test_17_explicit_rejection(self):
        self.assertFalse(
            approve_request(
                "BS03", "Emergency",
                "QL01", "Administration",
                approved=False,
                waiting_seconds=120
            )[0]
        )

    # GROUP 4: Temporary access

    def create_permission(self):
        permission, _ = grant_temporary_access(
            "BS03", "BN08", True,
            start_time=self.start
        )
        return permission

    def test_18_grant_permission(self):
        permission = self.create_permission()

        self.assertIsNotNone(permission)
        self.assertEqual(
            permission["expiry_time"],
            self.start + timedelta(minutes=30)
        )

    def test_19_without_approval(self):
        self.assertIsNone(
            grant_temporary_access(
                "BS03", "BN08", False
            )[0]
        )

    def test_20_invalid_duration(self):
        self.assertIsNone(
            grant_temporary_access(
                "BS03", "BN08", True, 61
            )[0]
        )

    def test_21_correct_patient(self):
        self.assertTrue(
            check_access(
                self.create_permission(),
                "BS03", "BN08",
                self.start + timedelta(minutes=10)
            )[0]
        )

    def test_22_wrong_patient(self):
        self.assertFalse(
            check_access(
                self.create_permission(),
                "BS03", "BN01",
                self.start + timedelta(minutes=10)
            )[0]
        )

    def test_23_wrong_user(self):
        self.assertFalse(
            check_access(
                self.create_permission(),
                "DD01", "BN08",
                self.start + timedelta(minutes=10)
            )[0]
        )

    def test_24_before_expiration(self):
        self.assertTrue(
            check_access(
                self.create_permission(),
                "BS03", "BN08",
                self.start + timedelta(minutes=29)
            )[0]
        )

    def test_25_at_expiration(self):
        permission = self.create_permission()

        self.assertFalse(
            check_access(
                permission, "BS03", "BN08",
                self.start + timedelta(minutes=30)
            )[0]
        )

        self.assertFalse(permission["active"])

    def test_26_revoked_permission(self):
        permission = self.create_permission()
        permission["active"] = False

        self.assertFalse(
            check_access(
                permission, "BS03", "BN08",
                self.start + timedelta(minutes=31)
            )[0]
        )

    # GROUP 5: Audit log and alert

    def create_log(self, result="GRANTED"):
        return write_audit_log(
            "BS03", "BN08", "LR-1",
            "BREAK_GLASS", result,
            event_time=self.start
        )

    def test_27_granted_log(self):
        log = self.create_log()

        self.assertEqual(log["result"], "GRANTED")
        self.assertEqual(log["reason"], "LR-1")

    def test_28_denied_log(self):
        log = self.create_log("DENIED")

        self.assertEqual(log["result"], "DENIED")

    def test_29_log_count(self):
        self.create_log()
        self.create_log("DENIED")

        self.assertEqual(len(audit_logs), 2)

    def test_30_alert_within_deadline(self):
        alert = send_security_alert(
            self.create_log(),
            self.start + timedelta(minutes=2)
        )

        self.assertTrue(alert["within_deadline"])

    def test_31_alert_at_deadline(self):
        alert = send_security_alert(
            self.create_log(),
            self.start + timedelta(minutes=5)
        )

        self.assertTrue(alert["within_deadline"])

    def test_32_late_alert(self):
        alert = send_security_alert(
            self.create_log(),
            self.start + timedelta(minutes=6)
        )

        self.assertFalse(alert["within_deadline"])

    # GROUP 6: Post-review

    def test_33_valid_review(self):
        review, _ = post_review(
            self.create_log(),
            "QL01", True, "Valid emergency",
            self.start + timedelta(hours=12)
        )

        self.assertTrue(review["within_deadline"])
        self.assertEqual(review["status"], "CLOSED")

    def test_34_review_at_deadline(self):
        review, _ = post_review(
            self.create_log(),
            "QL01", True, "Valid emergency",
            self.start + timedelta(hours=24)
        )

        self.assertTrue(review["within_deadline"])

    def test_35_late_review(self):
        review, _ = post_review(
            self.create_log(),
            "QL01", True, "Late review",
            self.start + timedelta(hours=25)
        )

        self.assertFalse(review["within_deadline"])

    def test_36_unjustified_access(self):
        review, _ = post_review(
            self.create_log(),
            "QL01", False, "Invalid justification",
            self.start + timedelta(hours=10)
        )

        self.assertEqual(
            review["status"],
            "INVESTIGATION_REQUIRED"
        )

    def test_37_self_review(self):
        review, _ = post_review(
            self.create_log(),
            "BS03", True, "Self review",
            self.start + timedelta(hours=5)
        )

        self.assertIsNone(review)

    def test_38_missing_review_note(self):
        review, _ = post_review(
            self.create_log(),
            "QL01", True, "",
            self.start + timedelta(hours=5)
        )

        self.assertIsNone(review)

    # GROUP 7: Integration testing

    def create_emergency_permission(self):
        permission, _ = process_break_glass(
            "BS03", "Emergency",
            "BN08", "LR-1",
            primary_idp_available=False,
            waiting_seconds=120,
            current_time=self.start
        )
        return permission

    def test_39_successful_request(self):
        permission, _ = process_break_glass(
            "BS03", "Emergency",
            "BN08", "LR-1",
            approver_id="QL01",
            approver_department="Administration",
            approved=True,
            current_time=self.start
        )

        self.assertIsNotNone(permission)

    def test_40_missing_reason(self):
        permission, _ = process_break_glass(
            "BS03", "Emergency", "BN08", ""
        )

        self.assertIsNone(permission)
        self.assertEqual(
            audit_logs[-1]["result"], "DENIED"
        )

    def test_41_mfa_failure(self):
        permission, _ = process_break_glass(
            "BS03", "Emergency", "BN08", "LR-1",
            mfa_correct=False
        )

        self.assertIsNone(permission)
        self.assertEqual(
            audit_logs[-1]["result"], "DENIED"
        )

    def test_42_primary_idp_outage(self):
        permission = self.create_emergency_permission()

        self.assertIsNotNone(permission)

        self.assertEqual(
            permission["approval_mode"],
            "Post-review required within 24 hours"
        )

    def test_43_rejected_request(self):
        permission, _ = process_break_glass(
            "BS03", "Emergency", "BN08", "LR-1",
            approver_id="QL01",
            approver_department="Administration",
            approved=False
        )

        self.assertIsNone(permission)

    def test_44_permitted_patient(self):
        self.assertTrue(
            check_access(
                self.create_emergency_permission(),
                "BS03", "BN08",
                self.start + timedelta(minutes=10)
            )[0]
        )

    def test_45_outside_scope(self):
        self.assertFalse(
            check_access(
                self.create_emergency_permission(),
                "BS03", "BN01",
                self.start + timedelta(minutes=10)
            )[0]
        )

    def test_46_expired_permission(self):
        self.assertFalse(
            check_access(
                self.create_emergency_permission(),
                "BS03", "BN08",
                self.start + timedelta(minutes=30)
            )[0]
        )

    def test_47_security_alert(self):
        permission = self.create_emergency_permission()

        self.assertTrue(
            permission["security_alert"]["within_deadline"]
        )

        self.assertEqual(len(security_alerts), 1)

    def test_48_post_review(self):
        permission = self.create_emergency_permission()

        review, _ = post_review(
            permission["audit_log"],
            "QL01", True, "Valid emergency access",
            self.start + timedelta(hours=12)
        )

        self.assertEqual(review["status"], "CLOSED")
        self.assertTrue(review["within_deadline"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
