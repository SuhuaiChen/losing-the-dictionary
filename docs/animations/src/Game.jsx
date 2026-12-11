// 1 · The game: one real round from the logs ("red circle pushes red square" -> RC>RS).
import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { C, Stage, Shape, Message, Player, Caption, fade, clamp, MONO } from "./lib.jsx";

const KEY = [["R", "red"], ["C", "circle"], [">", "pushes"], ["R", "red"], ["S", "square"]];

export function Game() {
  const f = useCurrentFrame();
  const push = interpolate(f, [30, 70], [0, 1], clamp);
  const typed = Math.floor(interpolate(f, [90, 150], [0, 5.99], clamp));
  const fly = interpolate(f, [160, 190], [0, 1], clamp);
  const fill = (k) => fade(f, 200 + k * 14, 210 + k * 14);
  const stamp = fade(f, 250, 262);

  const panel = { position: "absolute", top: 150, height: 430, borderRadius: 22, background: C.soft, boxSizing: "border-box", padding: 26 };
  const step = (n, text) => <div style={{ fontSize: 22, fontWeight: 700, color: C.mute, marginBottom: 14 }}>{n} · {text}</div>;

  return (
    <Stage title="The game: describe a scene in 5 characters" sub="Two AI players. One sees a picture, the other must rebuild it.">
      {/* sender */}
      <div style={{ ...panel, left: 56, width: 360 }}>
        {step(1, "The sender sees a scene")}
        <div style={{ position: "relative", height: 120, marginTop: 30 }}>
          <div style={{ position: "absolute", left: 40 + push * 90, top: 20 }}><Shape kind="circle" colour="red" size={76} /></div>
          <div style={{ position: "absolute", left: 200 + Math.max(0, push - 0.55) * 90, top: 20 }}><Shape kind="square" colour="red" size={76} /></div>
        </div>
        <div style={{ fontSize: 24, textAlign: "center", marginTop: 6 }}>red circle <b>pushes</b> red square</div>
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 14, display: "flex", justifyContent: "center" }}><Player size={86} label="Sender" /></div>
      </div>

      {/* message */}
      <div style={{ ...panel, left: 460, width: 360, background: "#fff", border: `2px dashed ${C.line}` }}>
        {step(2, "…and types a tiny message")}
        <div style={{ display: "flex", justifyContent: "center", marginTop: 34, transform: `translateX(${fly * 40}px)`, opacity: 1 - fly * 0.25 }}>
          <Message text="RC>RS" reveal={typed} size={60} />
        </div>
        <div style={{ display: "flex", justifyContent: "center", gap: 6, marginTop: 10 }}>
          {KEY.map(([ch, w], i) => (
            <div key={i} style={{ width: 49, textAlign: "center", fontSize: 14, color: C.mute, opacity: i < typed ? 1 : 0 }}>{w}</div>
          ))}
        </div>
        <div style={{ fontSize: 21, color: C.mute, textAlign: "center", marginTop: 34, lineHeight: 1.4, opacity: fade(f, 140, 155) }}>
          Only 5 characters allowed,<br />so full sentences don't fit.<br />The pair has to <b style={{ color: C.ink }}>invent a code</b>.
        </div>
      </div>

      {/* receiver */}
      <div style={{ ...panel, left: 864, width: 360 }}>
        {step(3, "The receiver rebuilds it")}
        {[["actor", "red circle"], ["action", "pushes"], ["object", "red square"]].map(([k, v], i) => (
          <div key={k} style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 12 }}>
            <div style={{ width: 70, fontSize: 19, color: C.mute }}>{k}</div>
            <div style={{ flex: 1, height: 42, background: "#fff", border: `2px solid ${C.line}`, borderRadius: 8, display: "flex", alignItems: "center", paddingLeft: 12, fontSize: 21, fontWeight: 600 }}>
              <span style={{ opacity: fill(i) }}>{v}</span>
            </div>
          </div>
        ))}
        <div style={{ border: `2px solid ${C.line}`, borderRadius: 8, padding: "6px 0", textAlign: "center", fontSize: 19, color: C.mute, marginTop: 4 }}>or answer: “I can’t tell”</div>
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 14, display: "flex", justifyContent: "center" }}><Player size={86} label="Receiver" /></div>
        <div style={{ position: "absolute", right: 14, top: 322, transform: `scale(${0.6 + stamp * 0.4}) rotate(-8deg)`, opacity: stamp,
          background: C.ink, color: "#fff", borderRadius: 12, padding: "8px 18px", fontSize: 26, fontWeight: 800 }}>✓ right</div>
      </div>

      <Caption f={f} at={258}>A computer program checks the answer exactly. <b style={{ color: C.ink }}>No AI judges anything.</b> Real message from the logs.</Caption>
    </Stage>
  );
}
