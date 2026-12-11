// Shared look for every animation: same palette and shapes as the static SVG figures.
import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export const C = {
  ink: "#1f2328", mute: "#59636e", faint: "#8b949e", line: "#d1d9e0", soft: "#f6f8fa", bg: "#ffffff",
  honest: "#257de0", guess: "#f47230", haiku: "#00b894",
  red: "#e23b3b", blue: "#2f6fe0", green: "#2fa15a", yellow: "#f0b90b",
};
export const FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif";
export const MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace";

export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };
export const fade = (f, a, b) => interpolate(f, [a, b], [0, 1], clamp);
export const useAppear = (start, damping = 14) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: f - start, fps, config: { damping } });
};

export function Stage({ children, title, sub }) {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", inset: 0, background: C.bg, fontFamily: FONT, color: C.ink }}>
      {title && (
        <div style={{ position: "absolute", left: 56, top: 40, right: 56, opacity: fade(f, 0, 12) }}>
          <div style={{ fontSize: 40, fontWeight: 750, letterSpacing: -0.5 }}>{title}</div>
          {sub && <div style={{ fontSize: 24, color: C.mute, marginTop: 6 }}>{sub}</div>}
        </div>
      )}
      {children}
    </div>
  );
}

export function Shape({ kind, colour, size = 40 }) {
  const fill = C[colour] || colour;
  const s = size;
  let el;
  if (kind === "circle") el = <circle cx={s / 2} cy={s / 2} r={s / 2 - 1} fill={fill} />;
  else if (kind === "square") el = <rect x={2} y={2} width={s - 4} height={s - 4} rx={3} fill={fill} />;
  else if (kind === "triangle") el = <path d={`M${s / 2} 1 L${s - 1} ${s - 2} H1 Z`} fill={fill} />;
  else {
    const pts = [];
    for (let i = 0; i < 10; i++) {
      const r = i % 2 ? s * 0.21 : s * 0.5 - 1, a = -Math.PI / 2 + (i * Math.PI) / 5;
      pts.push(`${(s / 2 + r * Math.cos(a)).toFixed(1)},${(s / 2 + 2 + r * Math.sin(a)).toFixed(1)}`);
    }
    el = <polygon points={pts.join(" ")} fill={fill} />;
  }
  return <svg width={s} height={s} viewBox={`0 0 ${s} ${s}`} style={{ display: "block" }}>{el}</svg>;
}

// one letter of a message
export function Tile({ ch, size = 54, hot = false, dim = false, style }) {
  return (
    <div style={{
      width: size * 0.82, height: size, borderRadius: 8, display: "flex", alignItems: "center", justifyContent: "center",
      fontFamily: MONO, fontWeight: 700, fontSize: size * 0.56,
      background: hot ? C.guess : "#fff", color: hot ? "#fff" : dim ? C.faint : C.ink,
      border: `2px solid ${hot ? C.guess : "#c3ccd4"}`, boxSizing: "border-box", ...style,
    }}>{ch}</div>
  );
}

export function Message({ text, size = 54, reveal = 99, hot = [], gap = 6 }) {
  return (
    <div style={{ display: "flex", gap }}>
      {Array.from(text).map((ch, i) => (
        <div key={i} style={{ opacity: i < reveal ? 1 : 0, transform: `translateY(${i < reveal ? 0 : 8}px)` }}>
          <Tile ch={ch} size={size} hot={hot.includes(i)} />
        </div>
      ))}
    </div>
  );
}

// a small friendly AI player: rounded head, eyes, antenna
export function Player({ label, colour = "#dfe5eb", size = 110, badge, mood = "plain", sub }) {
  const s = size;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", width: s * 1.6 }}>
      <svg width={s} height={s} viewBox="0 0 100 100" style={{ overflow: "visible" }}>
        <line x1="50" y1="4" x2="50" y2="18" stroke={C.ink} strokeWidth="3" />
        <circle cx="50" cy="5" r="5" fill={C.ink} />
        <rect x="12" y="18" width="76" height="64" rx="18" fill={colour} stroke={C.ink} strokeWidth="3" />
        <circle cx="36" cy="46" r="7" fill={C.ink} />
        <circle cx="64" cy="46" r="7" fill={C.ink} />
        {mood === "unsure"
          ? <path d="M38 66 Q44 62 50 66 T62 66" fill="none" stroke={C.ink} strokeWidth="3" strokeLinecap="round" />
          : <path d="M38 64 Q50 72 62 64" fill="none" stroke={C.ink} strokeWidth="3" strokeLinecap="round" />}
        <rect x="30" y="84" width="40" height="12" rx="5" fill={colour} stroke={C.ink} strokeWidth="3" />
        {badge && (
          <g>
            <rect x="62" y="0" width="44" height="22" rx="11" fill={C.ink} />
            <text x="84" y="15.5" textAnchor="middle" fontSize="13" fontWeight="700" fill="#fff" fontFamily={FONT}>{badge}</text>
          </g>
        )}
      </svg>
      {label && <div style={{ fontSize: 22, fontWeight: 700, marginTop: 8, textAlign: "center" }}>{label}</div>}
      {sub && <div style={{ fontSize: 17, color: C.mute, textAlign: "center", lineHeight: 1.25 }}>{sub}</div>}
    </div>
  );
}

// a paper teaching note; lines = how much is written (0..1)
export function Note({ w = 90, filled = 1, empty = false, colour = C.ink, label }) {
  const h = w * 1.25;
  const rows = 6;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
      <svg width={w} height={h} viewBox="0 0 80 100">
        <path d="M6 2 H58 L76 20 V98 H6 Z" fill="#fff" stroke={colour} strokeWidth="3" strokeLinejoin="round" />
        <path d="M58 2 V20 H76" fill="none" stroke={colour} strokeWidth="3" strokeLinejoin="round" />
        {!empty && Array.from({ length: rows }).map((_, i) => {
          const k = Math.max(0, Math.min(1, filled * rows - i));
          return k > 0 ? <line key={i} x1="16" y1={34 + i * 10} x2={16 + (i === rows - 1 ? 30 : 50) * k} y2={34 + i * 10} stroke={colour} strokeWidth="3.5" strokeLinecap="round" /> : null;
        })}
        {empty && <text x="41" y="64" textAnchor="middle" fontSize="15" fontWeight="700" fill={C.faint} fontFamily={FONT}>empty</text>}
      </svg>
      {label && <div style={{ fontSize: 17, color: C.mute, marginTop: 4, textAlign: "center" }}>{label}</div>}
    </div>
  );
}

// result marks: c = right, w = wrong, q = "I can't tell"
export function Mark({ kind, size = 40 }) {
  const common = { width: size, height: size, borderRadius: 8, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 800, fontSize: size * 0.6, boxSizing: "border-box" };
  if (kind === "c") return <div style={{ ...common, background: C.ink, color: "#fff" }}>✓</div>;
  if (kind === "w") return <div style={{ ...common, background: C.guess, color: "#fff" }}>✗</div>;
  return <div style={{ ...common, border: `3px solid ${C.ink}`, color: C.ink, fontSize: size * 0.55 }}>?</div>;
}

export function Bubble({ children, colour = C.ink, style }) {
  return (
    <div style={{ position: "relative", background: "#fff", border: `3px solid ${colour}`, borderRadius: 18, padding: "12px 20px", fontSize: 26, fontWeight: 650, ...style }}>
      {children}
    </div>
  );
}

export function Pill({ children, colour, style }) {
  return <span style={{ display: "inline-block", background: colour, color: "#fff", borderRadius: 999, padding: "4px 14px", fontSize: 20, fontWeight: 700, ...style }}>{children}</span>;
}

export function Caption({ children, at, f, bottom = 34 }) {
  return (
    <div style={{ position: "absolute", left: 56, right: 56, bottom, fontSize: 25, color: C.mute, opacity: fade(f, at, at + 12), lineHeight: 1.35 }}>{children}</div>
  );
}
