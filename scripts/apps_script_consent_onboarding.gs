/**
 * Google Apps Script for Sheet 1 (PerandamPsi_Pilot_Private_Identity_Consent).
 * Trigger: From spreadsheet -> On form submit -> onConsentFormSubmit
 *
 * Expects Consent Google Form columns in the linked Form responses sheet:
 *   Timestamp | legal_name | email | is_minor | guardian_name | guardian_email | pseudonym | policy_consent_v1_0_0
 * Writes assigned participant_id, consent_utc, and status into the next 3 columns (I, J, K).
 */
function onConsentFormSubmit(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    const sheet = e.range.getSheet();
    const row = e.range.getRow();
    const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];

    // Ensure output columns exist
    const outCols = ["participant_id", "consent_utc", "status"];
    outCols.forEach((colName) => {
      if (headers.indexOf(colName) === -1) {
        sheet.getRange(1, headers.length + 1).setValue(colName);
        headers.push(colName);
      }
    });

    const idx = (name) => headers.indexOf(name) + 1;
    const val = (name) => String(sheet.getRange(row, idx(name)).getValue() || "").trim();

    const legalName = val("legal_name");
    const email = val("email");
    const isMinor = val("is_minor").toLowerCase().includes("under 18");
    const guardianName = val("guardian_name");
    const guardianEmail = val("guardian_email");
    const pseudonym = val("pseudonym");

    const utcNow = new Date().toISOString().replace(/\.\d{3}Z$/, "Z");
    sheet.getRange(row, idx("consent_utc")).setValue(utcNow);

    // Minor safeguarding gate: require guardian_email before issuing ID
    if (isMinor && !guardianEmail.includes("@")) {
      sheet.getRange(row, idx("status")).setValue("PENDING_GUARDIAN_EMAIL");
      MailApp.sendEmail({
        to: "b.sankarganesh@gmail.com",
        subject: "[Action Needed] Minor consent missing guardian email",
        body: `Row ${row} (${legalName}, ${email}) selected Under 18 without a valid guardian_email. No FC-ID was issued.`
      });
      return;
    }

    // Assign next FC-XXX ID (avoid duplicates if email already exists)
    const idCol = idx("participant_id");
    const emailCol = idx("email");
    const lastRow = sheet.getLastRow();
    let assignedId = "";
    let maxNum = 0;

    if (lastRow > 1) {
      const existingEmails = sheet.getRange(2, emailCol, lastRow - 1, 1).getValues().flat();
      const existingIds = sheet.getRange(2, idCol, lastRow - 1, 1).getValues().flat();
      for (let i = 0; i < existingIds.length; i++) {
        const curId = String(existingIds[i] || "").trim();
        const match = /^FC-(\d{3})$/.exec(curId);
        if (match) maxNum = Math.max(maxNum, parseInt(match[1], 10));
        if (i + 2 !== row && String(existingEmails[i] || "").trim().toLowerCase() === email.toLowerCase() && curId) {
          assignedId = curId;
        }
      }
    }

    if (!assignedId) {
      if (maxNum >= 20) {
        sheet.getRange(row, idx("status")).setValue("WAITLISTED_CAP_20");
        const waitMail = {
          to: email,
          replyTo: "b.sankarganesh@gmail.com",
          subject: "Founding Circle Pilot Full — You Are on the Priority List",
          body: [
            `Hi ${legalName},`,
            "",
            "Thank you for your interest in the PerandamΨ Cosmic Galaxy Challenge Founding Circle pilot!",
            "All 20 pilot seats are now filled, so we have placed you on our priority notification list for the 2027 public challenge.",
            "",
            "Best regards,",
            "B Sankar Ganesh (b.sankarganesh@gmail.com)"
          ].join("\n")
        };
        if (isMinor && guardianEmail) waitMail.cc = guardianEmail;
        MailApp.sendEmail(waitMail);
        MailApp.sendEmail({
          to: "b.sankarganesh@gmail.com",
          subject: "[Cap Reached] 20-participant pilot limit reached",
          body: `Row ${row} (${legalName}, ${email}) was waitlisted because 20 seats are filled. You may turn off 'Accepting responses' on the Consent Form.`
        });
        return;
      }
      assignedId = "FC-" + String(maxNum + 1).padStart(3, "0");
    }

    sheet.getRange(row, idCol).setValue(assignedId);
    sheet.getRange(row, idx("status")).setValue("ACTIVE");

    const greeting = isMinor && guardianName
      ? `Hi ${legalName} and ${guardianName},`
      : `Hi ${legalName},`;

    const mailOptions = {
      to: email,
      replyTo: "b.sankarganesh@gmail.com",
      subject: "Your Participant ID & Mission 001 Access — PerandamΨ Cosmic Galaxy Challenge",
      body: [
        greeting,
        "",
        "Your consent is recorded (v1.0.0). Welcome to the Founding Circle pilot!",
        "",
        `- Your Private Participant ID: ${assignedId} (keep this private; use only this ID in the submission form — never your email or real name)`,
        `- Your Public Pseudonym: ${pseudonym}`,
        "- Mission Portal: https://sankarganeshb.github.io/cosmic-galaxy-challenge/mission-001.html",
        "- Optional Beginner Primer: https://sankarganeshb.github.io/cosmic-galaxy-academy/",
        "- Private Submission Form: https://forms.gle/5ZmBpkkqQ6LrN9KU8",
        "- Authoritative Deadline: 2026-12-26 23:59:59 IST (2026-12-26T18:29:59Z)",
        "",
        "You may resubmit using your same Participant ID before the deadline (your latest valid submission counts).",
        "If you need accessibility support, a receipt check, or email fallback, reply to b.sankarganesh@gmail.com.",
        "",
        "Enjoy investigating NGC 1300!",
        "B Sankar Ganesh"
      ].join("\n")
    };

    if (isMinor && guardianEmail) {
      mailOptions.cc = guardianEmail;
    }

    MailApp.sendEmail(mailOptions);
  } finally {
    lock.releaseLock();
  }
}
