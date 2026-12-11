// Render every animation to docs/media/<id>.gif (README) and, with --mp4, to docs/media/mp4/<id>.mp4 (full size, for video editing).
// Uses your installed Google Chrome; set CHROME=/path/to/chrome to override.
import { spawnSync } from "node:child_process";
import { mkdirSync } from "node:fs";
const ids = ["hero", "loop", "game", "relay", "sentence", "quiz", "dropped", "outsider", "drift", "smarter", "trade", "wrong", "grow", "design"];
const stills = ["poster", "scoreboard", "banner"];
const only = process.argv.slice(2).filter((a) => !a.startsWith("--"));
const mp4 = process.argv.includes("--mp4");
const chrome = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
mkdirSync("../media/mp4", { recursive: true });
for (const id of stills.filter((x) => !only.length || only.includes(x))) {
  console.log("rendering still", id);
  const r = spawnSync("npx", ["remotion", "still", "src/index.jsx", id, `../media/${id}.png`, "--browser-executable", chrome, "--log", "error"], { stdio: "inherit" });
  if (r.status) process.exit(r.status);
}
for (const id of only.length ? only.filter((x) => !stills.includes(x)) : ids) {
  const common = ["remotion", "render", "src/index.jsx", id, "--browser-executable", chrome, "--log", "error"];
  const gif = [...common, `../media/${id}.gif`, "--codec", "gif", "--scale", "0.625", "--every-nth-frame", "2"];
  console.log("rendering", id);
  let r = spawnSync("npx", gif, { stdio: "inherit" });
  if (r.status) process.exit(r.status);
  if (mp4) {
    r = spawnSync("npx", [...common, `../media/mp4/${id}.mp4`, "--codec", "h264", "--crf", "20"], { stdio: "inherit" });
    if (r.status) process.exit(r.status);
  }
}
