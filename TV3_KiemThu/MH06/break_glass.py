
from datetime import datetime, timedelta

# Valid emergency access reasons
VALID_REASONS = {
    "LR-1": "Life-threatening emergency",
    "LR-2": "Urgent consultation",
    "LR-3": "Patient transfer",
    "LR-4": "Emergency support",
    "LR-5": "Other"
}


def validate_request(patient_id, reason, note=""):

    if not patient_id or not patient_id.strip():
        return False, "Patient ID is required"

    if reason not in VALID_REASONS:
        return False, "Invalid or missing reason"

    if reason == "LR-5" and not note.strip():
        return False, "LR-5 requires a note"

    return True, "Valid request"




def authenticate_mfa(
    primary_idp_available=True,
    backup_idp_available=True,
    mfa_correct=True,
    elapsed_seconds=0,
    failed_attempts=0
):

    # Select identity provider
    if primary_idp_available:
        idp = "Primary IdP"

    elif backup_idp_available:
        idp = "Backup IdP"

    else:
        return False, "No IdP available"

    # Check previous failed attempts
    if failed_attempts >= 3:
        return False, "Account temporarily locked"

    # Check MFA timeout
    if elapsed_seconds > 60:
        return False, "MFA timeout"

    # Check MFA result
    if not mfa_correct:

        failed_attempts += 1

        if failed_attempts >= 3:
            return False, "Request cancelled - Locked for 15 minutes"

        return False, "Incorrect MFA"

    return True, f"MFA successful via {idp}"




def approve_request(
    requester_id,
    requester_department,
    approver_id=None,
    approver_department=None,
    approved=None,
    waiting_seconds=0
):

    # No response from approver
    if approved is None:

        if waiting_seconds >= 120:
            return True, "Post-review required within 24 hours"

        return False, "Waiting for approval"

    # Check approver information
    if not approver_id or not approver_department:
        return False, "Missing approver information"

    # Prevent self-approval
    if requester_id == approver_id:
        return False, "Self-approval is not allowed"

    # Prevent same-department approval
    if requester_department == approver_department:
        return False, "Same-department approval is not allowed"

    # Check approval decision
    if not approved:
        return False, "Request rejected by approver"

    return True, "Immediate approval granted"




def grant_temporary_access(
    user_id,
    patient_id,
    approval_granted,
    duration_minutes=30,
    start_time=None
):

    if not approval_granted:
        return None, "Approval is required"

    if not user_id or not patient_id:
        return None, "Missing user or patient ID"

    if duration_minutes <= 0 or duration_minutes > 60:
        return None, "Invalid access duration"

    if start_time is None:
        start_time = datetime.now()

    permission = {
        "user_id": user_id,
        "patient_id": patient_id,
        "start_time": start_time,
        "expiry_time": start_time + timedelta(
            minutes=duration_minutes
        ),
        "active": True
    }

    return permission, "Temporary access granted"





def check_access(
    permission,
    user_id,
    patient_id,
    current_time=None
):

    if permission is None:
        return False, "No permission"

    if not permission["active"]:
        return False, "Permission revoked"

    if current_time is None:
        current_time = datetime.now()

    if current_time < permission["start_time"]:
        return False, "Permission not yet active"

    if current_time >= permission["expiry_time"]:
        permission["active"] = False
        return False, "Permission expired"

    if user_id != permission["user_id"]:
        return False, "Unauthorized user"

    if patient_id != permission["patient_id"]:
        return False, "Patient outside permitted scope"

    return True, "Access allowed"





# Simulated audit log storage
audit_logs = []


def write_audit_log(
    user_id,
    patient_id,
    reason,
    action,
    result,
    note="",
    event_time=None
):

    if event_time is None:
        event_time = datetime.now()

    log = {
        "user_id": user_id,
        "patient_id": patient_id,
        "reason": reason,
        "action": action,
        "result": result,
        "note": note,
        "event_time": event_time
    }

    audit_logs.append(log)

    return log



# Simulated security alert storage
security_alerts = []


def send_security_alert(log, alert_time=None):

    if alert_time is None:
        alert_time = datetime.now()

    delay_seconds = (
        alert_time - log["event_time"]
    ).total_seconds()

    alert = {
        "user_id": log["user_id"],
        "patient_id": log["patient_id"],
        "reason": log["reason"],
        "result": log["result"],
        "alert_time": alert_time,
        "delay_seconds": delay_seconds,
        "within_deadline": (
            0 <= delay_seconds <= 300
        )
    }

    security_alerts.append(alert)

    return alert




# Simulated post-review storage
post_reviews = []


def post_review(
    log,
    reviewer_id,
    justified,
    review_note,
    review_time=None
):

    if not reviewer_id:
        return None, "Reviewer is required"

    if reviewer_id == log["user_id"]:
        return None, "Self-review is not allowed"

    if not review_note.strip():
        return None, "Review note is required"

    if not isinstance(justified, bool):
        return None, "Review decision is required"

    if review_time is None:
        review_time = datetime.now()

    elapsed_seconds = (
        review_time - log["event_time"]
    ).total_seconds()

    if elapsed_seconds < 0:
        return None, "Invalid review time"

    review = {
        "user_id": log["user_id"],
        "patient_id": log["patient_id"],
        "reason": log["reason"],
        "reviewer_id": reviewer_id,
        "review_time": review_time,
        "review_note": review_note,
        "justified": justified,
        "within_deadline": elapsed_seconds <= 86400,
        "status": (
            "CLOSED" if justified
            else "INVESTIGATION_REQUIRED"
        )
    }

    post_reviews.append(review)

    return review, "Review recorded"




def process_break_glass(
    user_id,
    department,
    patient_id,
    reason,
    note="",
    primary_idp_available=True,
    backup_idp_available=True,
    mfa_correct=True,
    elapsed_seconds=0,
    failed_attempts=0,
    approver_id=None,
    approver_department=None,
    approved=None,
    waiting_seconds=0,
    duration_minutes=30,
    current_time=None
):

    if current_time is None:
        current_time = datetime.now()

    # Record unsuccessful requests
    def deny(message, result="DENIED"):
        write_audit_log(
            user_id,
            patient_id,
            reason,
            "BREAK_GLASS",
            result,
            note=message,
            event_time=current_time
        )

        return None, message

    # Step 1: Validate request
    valid, message = validate_request(
        patient_id, reason, note
    )

    if not valid:
        return deny(message)

    # Step 2: Authenticate MFA
    authenticated, message = authenticate_mfa(
        primary_idp_available,
        backup_idp_available,
        mfa_correct,
        elapsed_seconds,
        failed_attempts
    )

    if not authenticated:
        return deny(message)

    # Step 3: Approval
    approval_granted, approval_message = approve_request(
        user_id,
        department,
        approver_id,
        approver_department,
        approved,
        waiting_seconds
    )

    if not approval_granted:

        if approval_message == "Waiting for approval":
            return deny(approval_message, "PENDING")

        return deny(approval_message)

    # Step 4: Grant temporary permission
    permission, message = grant_temporary_access(
        user_id,
        patient_id,
        approval_granted,
        duration_minutes,
        current_time
    )

    if permission is None:
        return deny(message)

    permission["approval_mode"] = approval_message

    # Step 5: Write audit log
    log = write_audit_log(
        user_id,
        patient_id,
        reason,
        "BREAK_GLASS",
        "GRANTED",
        note=note,
        event_time=current_time
    )

    # Step 6: Generate security alert
    alert = send_security_alert(
        log,
        current_time
    )

    permission["audit_log"] = log
    permission["security_alert"] = alert

    return permission, "Break Glass granted"




# Manual testing
if __name__ == "__main__":

    print(validate_request("BN01", "LR-1"))

    print(validate_request("", "LR-1"))

    print(validate_request("BN01", ""))

    print(validate_request("BN01", "LR-5"))

    print(validate_request(
        "BN01",
        "LR-5",
        "Urgent medical support"
    ))


    print("\n--- MFA TESTING ---")

    # Normal authentication
    print(authenticate_mfa())

    # Primary IdP failure
    print(authenticate_mfa(
        primary_idp_available=False
    ))

    # Both IdPs unavailable
    print(authenticate_mfa(
        primary_idp_available=False,
        backup_idp_available=False
    ))

    # MFA timeout
    print(authenticate_mfa(
        elapsed_seconds=61
    ))

    # Incorrect MFA
    print(authenticate_mfa(
        mfa_correct=False
    ))

    # Third failed attempt
    print(authenticate_mfa(
        mfa_correct=False,
        failed_attempts=2
    ))



    print("\n--- APPROVAL TESTING ---")

    # TC12: Valid approval
    print(approve_request(
        "BS03", "Emergency",
        "QL01", "Administration",
        approved=True
    ))

    # TC13: Self-approval
    print(approve_request(
        "BS03", "Emergency",
        "BS03", "Emergency",
        approved=True
    ))

    # TC14: Same-department approval
    print(approve_request(
        "BS03", "Emergency",
        "BS04", "Emergency",
        approved=True
    ))

    # TC15: Waiting for approval
    print(approve_request(
        "BS03", "Emergency",
        waiting_seconds=119
    ))

    # TC16: No response after 2 minutes
    print(approve_request(
        "BS03", "Emergency",
        waiting_seconds=120
    ))

    # TC17: Explicit rejection
    print(approve_request(
        "BS03", "Emergency",
        "QL01", "Administration",
        approved=False,
        waiting_seconds=120
    ))




    print("\n--- TEMPORARY ACCESS TESTING ---")

    start = datetime(2026, 12, 18, 10, 0, 0)

    # TC18: Grant valid temporary access
    permission, message = grant_temporary_access(
        "BS03", "BN08", True,
        start_time=start
    )

    print("TC18:", message)

    # TC19: No approval
    print("TC19:", grant_temporary_access(
        "BS03", "BN08", False
    )[1])

    # TC20: Duration exceeds 60 minutes
    print("TC20:", grant_temporary_access(
        "BS03", "BN08", True, 61
    )[1])

    # TC21: Correct patient
    print("TC21:", check_access(
        permission, "BS03", "BN08",
        start + timedelta(minutes=10)
    ))

    # TC22: Different patient
    print("TC22:", check_access(
        permission, "BS03", "BN01",
        start + timedelta(minutes=10)
    ))

    # TC23: Different user
    print("TC23:", check_access(
        permission, "DD01", "BN08",
        start + timedelta(minutes=10)
    ))

    # TC24: Access before expiration
    print("TC24:", check_access(
        permission, "BS03", "BN08",
        start + timedelta(minutes=29)
    ))

    # TC25: Access at expiration
    print("TC25:", check_access(
        permission, "BS03", "BN08",
        start + timedelta(minutes=30)
    ))

    # TC26: Access after revocation
    print("TC26:", check_access(
        permission, "BS03", "BN08",
        start + timedelta(minutes=31)
    ))



    print("\n--- AUDIT LOG TESTING ---")

    event = datetime(2026, 12, 18, 10, 0, 0)

    # TC27: Log successful request
    log1 = write_audit_log(
        "BS03", "BN08", "LR-1",
        "BREAK_GLASS", "GRANTED",
        event_time=event
    )

    print("TC27:", log1["result"])

    # TC28: Log denied request
    log2 = write_audit_log(
        "DD01", "BN01", "",
        "BREAK_GLASS", "DENIED",
        note="Missing reason",
        event_time=event
    )

    print("TC28:", log2["result"])

    # TC29: Verify number of logs
    print("TC29: Total logs =", len(audit_logs))

    print("\n--- SECURITY ALERT TESTING ---")

    # TC30: Alert after 2 minutes
    alert1 = send_security_alert(
        log1,
        event + timedelta(minutes=2)
    )

    print("TC30:", alert1["within_deadline"])

    # TC31: Alert at exactly 5 minutes
    alert2 = send_security_alert(
        log1,
        event + timedelta(minutes=5)
    )

    print("TC31:", alert2["within_deadline"])

    # TC32: Alert after 6 minutes
    alert3 = send_security_alert(
        log1,
        event + timedelta(minutes=6)
    )

    print("TC32:", alert3["within_deadline"])



    print("\n--- POST-REVIEW TESTING ---")

    # TC33: Valid review within 24 hours
    review1, message = post_review(
        log1,
        "QL01",
        True,
        "Emergency access was justified",
        event + timedelta(hours=12)
    )

    print("TC33:", review1["within_deadline"])
    print("Status:", review1["status"])

    # TC34: Review at exactly 24 hours
    review2, message = post_review(
        log1,
        "QL01",
        True,
        "Valid emergency access",
        event + timedelta(hours=24)
    )

    print("TC34:", review2["within_deadline"])

    # TC35: Late review
    review3, message = post_review(
        log1,
        "QL01",
        True,
        "Late review",
        event + timedelta(hours=25)
    )

    print("TC35:", review3["within_deadline"])

    # TC36: Unjustified access
    review4, message = post_review(
        log1,
        "QL01",
        False,
        "No valid emergency justification",
        event + timedelta(hours=10)
    )

    print("TC36:", review4["status"])

    # TC37: Self-review
    print("TC37:", post_review(
        log1,
        "BS03",
        True,
        "Self review",
        event + timedelta(hours=5)
    )[1])

    # TC38: Missing review note
    print("TC38:", post_review(
        log1,
        "QL01",
        True,
        "",
        event + timedelta(hours=5)
    )[1])



    print("\n--- INTEGRATION TESTING ---")

    # TC39: Successful emergency access
    permission, message = process_break_glass(
        "BS03", "Emergency",
        "BN08", "LR-1",
        approver_id="QL01",
        approver_department="Administration",
        approved=True,
        current_time=start
    )

    print("TC39:", message)

    # TC40: Missing reason
    print("TC40:", process_break_glass(
        "BS03", "Emergency",
        "BN08", ""
    )[1])

    # TC41: MFA failure
    print("TC41:", process_break_glass(
        "BS03", "Emergency",
        "BN08", "LR-1",
        mfa_correct=False
    )[1])

    # TC42: Primary IdP outage
    emergency_permission, message = process_break_glass(
        "BS03", "Emergency",
        "BN08", "LR-1",
        primary_idp_available=False,
        waiting_seconds=120,
        current_time=start
    )

    print("TC42:", message)
    print(
        "Approval mode:",
        emergency_permission["approval_mode"]
    )

    # TC43: Explicit rejection
    print("TC43:", process_break_glass(
        "BS03", "Emergency",
        "BN08", "LR-1",
        approver_id="QL01",
        approver_department="Administration",
        approved=False
    )[1])

    # TC44: Access permitted patient
    print("TC44:", check_access(
        emergency_permission,
        "BS03", "BN08",
        start + timedelta(minutes=10)
    ))

    # TC45: Access outside scope
    print("TC45:", check_access(
        emergency_permission,
        "BS03", "BN01",
        start + timedelta(minutes=10)
    ))

    # TC46: Expired permission
    print("TC46:", check_access(
        emergency_permission,
        "BS03", "BN08",
        start + timedelta(minutes=30)
    ))

    # TC47: Verify security alert
    print(
        "TC47:",
        emergency_permission["security_alert"]
        ["within_deadline"]
    )

    # TC48: Post-review
    review, message = post_review(
        emergency_permission["audit_log"],
        "QL01",
        True,
        "Emergency access was justified",
        start + timedelta(hours=12)
    )

    print("TC48:", review["status"])
    print("Within deadline:", review["within_deadline"])










