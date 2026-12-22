// Paste this into the "mac-record" session as a session script, triggered by the fileDidEnd event.
// Every finished recording file is appended to ~/ivrit-config/inbox/done.log, one full path per line.
if (event.eventType === "fileDidEnd") {
  const p = event.file.filePath;
  app.runShellCommand("echo " + app.shellEscapeArgument(p) + " >> ~/ivrit-config/inbox/done.log");
  console.log("mac-record: file ended " + p);
}
