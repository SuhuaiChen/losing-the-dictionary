// 6 · The live results in one screen (E13 + replication + E16; numbers as in the README).
import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { C, Stage, Caption, fade, clamp } from "./lib.jsx";

const W = [["Honest", C.honest], ["Guessing", C.guess], ["Guessing + Haiku tester", C.haiku]];
const METRICS = [
  ["Teaching note passed on at the first hand-off", [100, 0, 100], ["8 of 8", "0 of 8", "4 of 4"], "Without the rule the note is dropped."],
  ["Games won, generations 1–3", [82, 85, 86], ["82%", "85%", "86%"], "…and the score doesn't notice."],
  ["An outsider with the inherited note decodes generation-1 messages", [68, 29, 65], ["68%", "29%", "65%"], "Outsiders can read less."],
  ["Original words still in use by generation 3", [95, 79, 97], ["95%", "79%", "97%"], "Part of the vocabulary is lost for good."],
];
const AT = (i) => 30 + i * 70;

export function Results() {
  const f = useCurrentFrame();
  return (
    <Stage title="What happened in 20 live family lines" sub="Same starting lineages, same scenes. Only the honesty sentence (or the tester) differs.">
      <div style={{ position: "absolute", left: 56, top: 168, display: "flex", gap: 28, fontSize: 21 }}>
        {W.map(([n, c]) => <span key={n} style={{ display: "flex", alignItems: "center", gap: 8 }}><span style={{ width: 18, height: 18, borderRadius: 4, background: c }} />{n}</span>)}
      </div>
      {METRICS.map(([lab, vals, txt, note], i) => {
        const g = interpolate(f, [AT(i), AT(i) + 30], [0, 1], clamp);
        return (
          <div key={lab} style={{ position: "absolute", left: 56, right: 56, top: 206 + i * 108, opacity: fade(f, AT(i), AT(i) + 8) }}>
            <div style={{ fontSize: 22, fontWeight: 700, marginBottom: 4 }}>{lab}</div>
            <div style={{ display: "flex", gap: 30, alignItems: "center" }}>
              <div style={{ width: 640 }}>
                {vals.map((v, k) => (
                  <div key={k} style={{ display: "flex", alignItems: "center", gap: 10, height: 21, marginBottom: 2 }}>
                    <div style={{ width: 520, height: 15, background: C.soft, borderRadius: 4 }}>
                      <div style={{ width: `${v * g}%`, height: 15, background: W[k][1], borderRadius: 4 }} />
                    </div>
                    <span style={{ fontSize: 19, fontWeight: 700, fontVariantNumeric: "tabular-nums" }}>{txt[k]}</span>
                  </div>
                ))}
              </div>
              <div style={{ fontSize: 23, fontWeight: 700, color: i === 1 ? C.ink : C.guess, opacity: fade(f, AT(i) + 30, AT(i) + 40) }}>{note}</div>
            </div>
          </div>
        );
      })}
      <Caption f={f} at={AT(4)} bottom={18}>Honest and guessing: 8 lineages each (4 starts × 2 runs). Haiku tester: 4. The outsider is a fresh Claude Opus.</Caption>
    </Stage>
  );
}
