// 3 · How one generation works, ending in the hand-off to a newcomer.
import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { C, Stage, Player, Note, Tile, Caption, fade, clamp } from "./lib.jsx";

const STEPS = [
  ["Practice", "10 games, with feedback", 20, 110],
  ["Hidden test", "12 games we score", 110, 170],
  ["Write a note", "for the next player", 170, 240],
  ["Gatekeeper test", "is the note better?", 240, 300],
  ["Hand-off", "one player leaves", 300, 460],
];

export function Lineage() {
  const f = useCurrentFrame();
  const active = STEPS.findIndex(([, , a, b]) => f >= a && f < b);
  // practice: a message tile bouncing between the players
  const bounce = f >= 20 && f < 110 ? (Math.sin(((f - 20) / 18) * Math.PI) + 1) / 2 : 0;
  const games = Math.min(10, Math.max(0, Math.floor((f - 20) / 9) + 1));
  const leave = interpolate(f, [300, 326], [0, 1], clamp);
  const arrive = interpolate(f, [330, 362], [0, 1], clamp);
  const noteFill = interpolate(f, [175, 230], [0, 1], clamp);
  const noteToGate = interpolate(f, [240, 262], [0, 1], clamp);
  const noteToNew = interpolate(f, [340, 370], [0, 1], clamp);
  const gen = f >= 360 ? 1 : 0;

  // note position: above the players -> gate -> newcomer
  const nx = interpolate(noteToGate, [0, 1], [470, 960]) + (noteToNew > 0 ? interpolate(noteToNew, [0, 1], [0, -570]) : 0);
  const ny = interpolate(noteToGate, [0, 1], [300, 330]) + (noteToNew > 0 ? interpolate(noteToNew, [0, 1], [0, 120]) - Math.sin(Math.PI * noteToNew) * 80 : 0);

  return (
    <Stage title="How a family line of AI players works" sub="Each generation plays, writes down its code, and passes it on.">
      {/* step chips */}
      <div style={{ position: "absolute", left: 56, right: 56, top: 150, display: "flex", gap: 10 }}>
        {STEPS.map(([t, s], i) => (
          <div key={t} style={{ flex: 1, borderRadius: 14, padding: "10px 14px", background: i === active ? C.ink : C.soft, color: i === active ? "#fff" : C.mute, transition: "none" }}>
            <div style={{ fontSize: 21, fontWeight: 750 }}>{i + 1} · {t}</div>
            <div style={{ fontSize: 16, opacity: 0.85 }}>{s}</div>
          </div>
        ))}
      </div>

      {/* generation badge */}
      <div style={{ position: "absolute", right: 56, top: 250, textAlign: "right" }}>
        <div style={{ fontSize: 26, fontWeight: 800 }}>Generation {gen}</div>
        <div style={{ fontSize: 19, color: C.mute }}>scenes at level {gen}{gen ? " (two events)" : " (one event)"}</div>
      </div>

      {/* players */}
      <div style={{ position: "absolute", left: 170 - leave * 160, top: 420, opacity: 1 - leave }}>
        <Player label="Player A" size={120} />
      </div>
      <div style={{ position: "absolute", left: 170 - (1 - arrive) * 220, top: 420, opacity: arrive }}>
        <Player label="Newcomer" size={120} badge="new" sub="starts with only the note" />
      </div>
      <div style={{ position: "absolute", left: 600, top: 420 }}>
        <Player label="Player B" size={120} sub={f > 300 ? "stays on" : ""} />
      </div>

      {/* practice tile + counter */}
      {f >= 20 && f < 110 && (
        <>
          <div style={{ position: "absolute", left: 330 + bounce * 250, top: 430 }}><Tile ch={"RC>RS".charAt(games % 5)} size={44} /></div>
          <div style={{ position: "absolute", left: 330, top: 360, fontSize: 24, fontWeight: 700 }}>game {games} of 10</div>
        </>
      )}

      {/* hidden test */}
      <div style={{ position: "absolute", left: 360, top: 330, opacity: fade(f, 112, 122) * (1 - fade(f, 165, 172)), width: 520, fontSize: 22, lineHeight: 1.35 }}>
        <b>12 test games</b> on new and old scenes.<br />
        <span style={{ color: C.mute }}>We record the score. The players never see it.</span>
      </div>

      {/* note */}
      {f >= 172 && (
        <div style={{ position: "absolute", left: nx, top: ny }}>
          <Note w={76} filled={noteFill} label={f < 240 ? "teaching note" : ""} />
        </div>
      )}
      <div style={{ position: "absolute", left: 600, top: 296, width: 380, fontSize: 20, color: C.mute, opacity: fade(f, 180, 190) * (1 - fade(f, 236, 242)), lineHeight: 1.35 }}>
        A <b style={{ color: C.ink }}>note-writer</b> turns the generation's records into a short guide to the code (at most 1,500 characters).
      </div>

      {/* gate */}
      <div style={{ position: "absolute", left: 920, top: 320, width: 300, height: 200, borderRadius: 18, border: `3px dashed ${C.ink}`, opacity: fade(f, 238, 248) * (1 - fade(f, 330, 340)), boxSizing: "border-box", padding: "112px 16px 0", textAlign: "center" }}>
        <div style={{ fontSize: 20, fontWeight: 700 }}>Gatekeeper test</div>
        <div style={{ fontSize: 17, color: C.mute }}>Does the new note make a newcomer score higher?</div>
        <div style={{ position: "absolute", right: 14, top: 12, fontSize: 30, fontWeight: 800, opacity: fade(f, 280, 288) }}>✓</div>
      </div>

      <Caption f={f} at={378}>Repeat for generations 2 and 3. Scenes get harder each time, so the code has to grow, and the note is the only thing a newcomer inherits.</Caption>
    </Stage>
  );
}
