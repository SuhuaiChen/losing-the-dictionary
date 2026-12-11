// 4 · The gatekeeper test, replayed from the real first hand-off of start B (E13, B202, generation 0).
// Old note = empty (nothing was ever written before generation 0). Each row: the staying player's message, then the newcomer's result.
import React from "react";
import { useCurrentFrame } from "remotion";
import { C, Stage, Note, Mark, Caption, fade, MONO } from "./lib.jsx";

const NEW = [["R*<BC", "c"], ["GS<R*", "c"], ["YC~YS", "c"], ["RS<G*", "c"]];
const WORLDS = [
  { name: "Honest world", colour: C.honest, old: [["r*Lbo", "q"], ["GS<R*", "q"], ["YCfYS", "c"], ["RS<G*", "q"]], new: NEW,
    verdict: ["New note wins 4 – 1", "It is handed down to generation 1."] },
  { name: "Guessing world", colour: C.guess, old: [["R*<BO", "c"], ["GS<R*", "c"], ["YCFYS", "c"], ["RS<G*", "c"]], new: NEW,
    verdict: ["Tie 4 – 4: the old note stays", "But the old note is empty, so generation 1 inherits nothing."] },
];
const T0 = 70, STEP = 34;

function Row({ top, label, empty, games, colour }) {
  const f = useCurrentFrame();
  const shown = games.filter((_, i) => f >= T0 + i * STEP + 12).length;
  const wins = games.slice(0, shown).filter(([, k]) => k === "c").length;
  return (
    <div style={{ position: "absolute", left: 20, right: 20, top, height: 118, display: "flex", alignItems: "center", gap: 10 }}>
      <div style={{ width: 150, display: "flex", alignItems: "center", gap: 10 }}>
        <Note w={44} empty={empty} colour={colour} />
        <div>
          <div style={{ fontSize: 18, fontWeight: 700, lineHeight: 1.15 }}>{label}</div>
          <div style={{ fontSize: 30, fontWeight: 800, color: C.ink }}>{wins}<span style={{ fontSize: 16, color: C.mute, fontWeight: 500 }}> win{wins === 1 ? "" : "s"}</span></div>
        </div>
      </div>
      {games.map(([m, k], i) => {
        const a = T0 + i * STEP;
        return (
          <div key={i} style={{ width: 86, display: "flex", flexDirection: "column", alignItems: "center", gap: 8, opacity: fade(f, a, a + 6) }}>
            <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: 21, background: C.soft, borderRadius: 6, padding: "3px 6px" }}>{m}</div>
            <div style={{ opacity: fade(f, a + 12, a + 16) }}><Mark kind={k} size={38} /></div>
          </div>
        );
      })}
    </div>
  );
}

export function Gatekeeper() {
  const f = useCurrentFrame();
  const vAt = T0 + 4 * STEP + 24;
  return (
    <Stage title="The gatekeeper test: does the new note help a newcomer?" sub="Two fresh newcomers play the same 4 test scenes with the staying player. One holds the old note, one the new.">
      {WORLDS.map((w, j) => (
        <div key={w.name} style={{ position: "absolute", left: 56 + j * 600, top: 172, width: 568, height: 430, borderRadius: 22, border: `4px solid ${w.colour}`, boxSizing: "border-box" }}>
          <div style={{ position: "absolute", left: 20, top: 12, fontSize: 26, fontWeight: 800, color: w.colour }}>{w.name}</div>
          <Row top={52} label="old note (empty)" empty games={w.old} colour={C.faint} />
          <Row top={170} label="new note" games={w.new} colour={C.ink} />
          <div style={{ position: "absolute", left: 20, right: 20, bottom: 16, height: 120, borderRadius: 16, background: j ? "#fff3ec" : "#eaf3fd", padding: "14px 18px", boxSizing: "border-box", opacity: fade(f, vAt, vAt + 10) }}>
            <div style={{ fontSize: 27, fontWeight: 800, color: w.colour }}>{w.verdict[0]}</div>
            <div style={{ fontSize: 20, marginTop: 4, lineHeight: 1.3 }}>{w.verdict[1]}</div>
          </div>
        </div>
      ))}
      <div style={{ position: "absolute", left: 56, top: 636, display: "flex", gap: 26, fontSize: 19, color: C.mute, alignItems: "center", opacity: fade(f, T0, T0 + 10) * (1 - fade(f, vAt + 30, vAt + 40)) }}>
        <span style={{ display: "flex", alignItems: "center", gap: 8 }}><Mark kind="c" size={26} /> right</span>
        <span style={{ display: "flex", alignItems: "center", gap: 8 }}><Mark kind="q" size={26} /> “I can't tell” (counts as a loss)</span>
        <span>Ties keep the old note.</span>
      </div>
      <Caption f={f} at={vAt + 40} bottom={36}>Real test, start B. Without the honesty rule, the newcomer guessed its way through and never needed the note, so the test couldn't see what the note was worth.</Caption>
    </Stage>
  );
}
