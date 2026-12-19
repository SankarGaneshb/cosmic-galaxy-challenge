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

    // Assign unique random 6-digit FC-XXXXXX ID (avoid sequential guessing & duplicates)
    const idCol = idx("participant_id");
    const emailCol = idx("email");
    const lastRow = sheet.getLastRow();
    let assignedId = "";
    const existingIdSet = new Set();

    if (lastRow > 1) {
      const existingEmails = sheet.getRange(2, emailCol, lastRow - 1, 1).getValues().flat();
      const existingIds = sheet.getRange(2, idCol, lastRow - 1, 1).getValues().flat();
      for (let i = 0; i < existingIds.length; i++) {
        const curId = String(existingIds[i] || "").trim();
        if (curId) existingIdSet.add(curId);
        if (i + 2 !== row && String(existingEmails[i] || "").trim().toLowerCase() === email.toLowerCase() && curId) {
          assignedId = curId;
        }
      }
    }

    if (!assignedId) {
      if (existingIdSet.size >= 25) {
        sheet.getRange(row, idx("status")).setValue("WAITLISTED_CAP_25");
        const waitMail = {
          to: email,
          replyTo: "b.sankarganesh@gmail.com",
          subject: "Founding Circle Pilot Full — You Are on the Priority List",
          body: [
            `Hi ${legalName},`,
            "",
            "Thank you for your enthusiasm! Due to overwhelming response, we already expanded our Founding Circle pilot from 20 to 25 seats, and all 25 seats are now filled.",
            "We have placed you on our priority notification list for the 2027 public challenge.",
            "",
            "Best regards,",
            "B Sankar Ganesh (b.sankarganesh@gmail.com)"
          ].join("\n")
        };
        if (isMinor && guardianEmail) waitMail.cc = guardianEmail;
        MailApp.sendEmail(waitMail);
        MailApp.sendEmail({
          to: "b.sankarganesh@gmail.com",
          subject: "[Cap Reached] 25-participant extended pilot limit reached",
          body: `Row ${row} (${legalName}, ${email}) was waitlisted because all 25 seats are filled. You may turn off 'Accepting responses' on the Consent Form.`
        });
        return;
      }
      do {
        assignedId = "FC-" + String(Math.floor(100000 + Math.random() * 900000));
      } while (existingIdSet.has(assignedId));

      if (existingIdSet.size === 20) {
        MailApp.sendEmail({
          to: "b.sankarganesh@gmail.com",
          subject: "[Pilot Milestone] 20 participants reached — extended seats 21–25 now active",
          body: "20 participants have onboarded! Extended seats 21–25 are now open automatically."
        });
      }
    }

    sheet.getRange(row, idCol).setValue(assignedId);
    sheet.getRange(row, idx("status")).setValue("ACTIVE");

    const greeting = isMinor && guardianName
      ? `Hi ${legalName} and ${guardianName},`
      : `Hi ${legalName},`;

    const prefilledFormUrl = `https://docs.google.com/forms/d/e/1FAIpQLSf7k93GZS5VVx0g3wj1kWyUL9zh_QCcmD6KB6zpLylLflwRNQ/viewform?usp=pp_url&entry.1166675590=${encodeURIComponent(assignedId)}&entry.1464225433=1.0.0&entry.789525316=1.0.0`;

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
        `- Your Pre-Filled Submission Form: ${prefilledFormUrl}`,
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
