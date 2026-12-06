"use strict";

const { spawnSync } = require("child_process");
const path = require("path");

function runPythonEntry(relativeScript, label) {
  const scriptPath = path.resolve(__dirname, "..", relativeScript);
  const args = [scriptPath, ...process.argv.slice(2)];

  const candidates =
    process.platform === "win32"
      ? [
          { cmd: "python", prefix: [] },
          { cmd: "py", prefix: ["-3"] },
          { cmd: "python3", prefix: [] },
        ]
      : [
          { cmd: "python3", prefix: [] },
          { cmd: "python", prefix: [] },
        ];

  for (const candidate of candidates) {
    const res = spawnSync(candidate.cmd, [...candidate.prefix, ...args], {
      stdio: "inherit",
    });
    if (res.error && res.error.code === "ENOENT") {
      continue;
    }
    if (res.error) {
      console.error(`Failed to start ${candidate.cmd}: ${res.error.message}`);
      process.exit(1);
    }
    process.exit(res.status === null ? 1 : res.status);
  }

  console.error(
    `Python 3.9+ is required to run ${label}. Install Python and try again.`
  );
  process.exit(1);
}

module.exports = { runPythonEntry };

