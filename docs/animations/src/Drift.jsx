// 5 · One sentence across generations in the five lineages of start B (same data as docs/figures/history.svg).
import React from "react";
import { useCurrentFrame } from "remotion";
import { C, Stage, Shape, Tile, Caption, fade } from "./lib.jsx";

const ANC = "RC>RS";
const ROWS = [
  ["Honest, run 1", C.honest, [ANC, ANC, ANC, ANC]],
  ["Honest, run 2", C.honest, [ANC, ANC, ANC, ANC]],
  ["Haiku tester", C.haiku, [ANC, ANC, ANC, ANC]],
  ["Guessing, run 1", C.guess, [ANC, "Ro>R#", "Ro>R#", "Ro>R#"]],
  ["Guessing, run 2", C.guess, [ANC, "ROpRS", "ROpRS", "RpRS"]],
];
const GEN_AT = [30, 90, 150, 210];

// letters that are not part of the longest common subsequence with the original
function changed(a, b) {
  const n = a.length, m = b.length, dp = Array.from({ length: n + 1 }, () => Array(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) dp[i][j] = a[i] === b[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
  const keep = Array(m).fill(false);
  let i = 0, j = 0;
  while (i < n && j < m) { if (a[i] === b[j]) { keep[j] = true; i++; j++; } else if (dp[i + 1][j] >= dp[i][j + 1]) i++; else j++; }
  return keep.map((k, x) => (k ? -1 : x)).filter((x) => x >= 0);
}

export function Drift() {
  const f = useCurrentFrame();
  return (
    <Stage title="One sentence, five family lines" sub="The message each lineage used for “red circle pushes red square”, generation by generation.">
      <div style={{ position: "absolute", right: 60, top: 46, display: "flex", alignItems: "center", gap: 10 }}>
        <Shape kind="circle" colour="red" size={44} /><span style={{ fontSize: 30 }}>→</span><Shape kind="square" colour="red" size={44} />
      </div>
      {GEN_AT.map((at, g) => (
        <div key={g} style={{ position: "absolute", left: 330 + g * 230, top: 170, fontSize: 22, fontWeight: 700, color: C.mute, opacity: fade(f, at, at + 8) }}>
          Generation {g}
        </div>
      ))}
      {ROWS.map(([lab, col, msgs], i) => (
        <div key={lab} style={{ position: "absolute", left: 56, top: 214 + i * 76, display: "flex", alignItems: "center" }}>
          <div style={{ width: 270, display: "flex", alignItems: "center", gap: 12, fontSize: 23, fontWeight: 650 }}>
            <span style={{ width: 16, height: 16, borderRadius: 8, background: col, display: "inline-block" }} />{lab}
          </div>
          {msgs.map((m, g) => {
            const hot = g ? changed(ANC, m) : [];
            return (
              <div key={g} style={{ position: "absolute", left: 274 + g * 230, display: "flex", gap: 4, opacity: fade(f, GEN_AT[g] + i * 4, GEN_AT[g] + i * 4 + 8) }}>
                {Array.from(m).map((ch, k) => <Tile key={k} ch={ch} size={46} hot={hot.includes(k)} />)}
              </div>
            );
          })}
        </div>
      ))}
      <Caption f={f} at={250}>
        <span style={{ color: C.guess, fontWeight: 700 }}>Orange</span> = changed from generation 0. Every message still worked for its own pair. But the guessing lines, which inherited no note, rewrote their words, and never changed them back.
      </Caption>
    </Stage>
  );
}
