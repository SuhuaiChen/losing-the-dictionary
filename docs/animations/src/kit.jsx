// Visual kit for the explainer clips: big type, one idea per beat, concrete objects.
import React, { createContext, useContext } from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export const K = {
  ink: "#1f2328", mute: "#59636e", faint: "#9aa4ae", line: "#d1d9e0", soft: "#f3f5f7", bg: "#ffffff",
  honest: "#257de0", guess: "#f47230", haiku: "#00b894",
  ok: "#1a7f37", bad: "#cf222e",
  red: "#e23b3b", blue: "#2f6fe0", green: "#2fa15a", yellow: "#f0b90b",
  book: "#2b3a55",
};
export const FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif";
export const MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace";
const CL = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

// Set by the video (talk.jsx): the scene's own headlines and captions are hidden, the talk draws its own.
export const TalkMode = createContext(false);

export const lerp = (f, a, b, x, y) => interpolate(f, [a, b], [x, y], CL);
export const inOut = (f, a, b, d = 10) => Math.min(lerp(f, a, a + d, 0, 1), lerp(f, b - d, b, 1, 0));
export function usePop(at, damping = 12) {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: f - at, fps, config: { damping } });
}

export function Canvas({ children }) {
  return <div style={{ position: "absolute", inset: 0, background: K.bg, fontFamily: FONT, color: K.ink, overflow: "hidden" }}>{children}</div>;
}

// big headline that can change per beat: beats = [[from, to, text], ...]
export function Headline({ beats, top = 46, force = false }) {
  const f = useCurrentFrame();
  if (useContext(TalkMode) && !force) return null;
  return (
    <>
      {beats.map(([a, b, text], i) => (
        <div key={i} style={{ position: "absolute", left: 60, right: 60, top, fontSize: 52, fontWeight: 800, letterSpacing: -1, lineHeight: 1.1,
          opacity: inOut(f, a, b, 8), transform: `translateY(${lerp(f, a, a + 10, 14, 0)}px)` }}>{text}</div>
      ))}
    </>
  );
}

export function Caption({ beats, bottom = 44, size = 34 }) {
  const f = useCurrentFrame();
  if (useContext(TalkMode)) return null;
  return (
    <>
      {beats.map(([a, b, text], i) => (
        <div key={i} style={{ position: "absolute", left: 60, right: 60, bottom, fontSize: size, fontWeight: 600, color: K.mute, lineHeight: 1.25, opacity: inOut(f, a, b, 8) }}>{text}</div>
      ))}
    </>
  );
}

// a friendly AI character
export function Bot({ size = 140, body = "#dfe6ee", mood = "happy", badge, magnifier = false, label, labelColor = K.ink, style }) {
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", ...style }}>
      <svg width={size} height={size} viewBox="0 0 100 100" style={{ overflow: "visible" }}>
        <line x1="50" y1="6" x2="50" y2="18" stroke={K.ink} strokeWidth="3.5" />
        <circle cx="50" cy="6" r="5.5" fill={K.ink} />
        <rect x="10" y="18" width="80" height="66" rx="24" fill={body} stroke={K.ink} strokeWidth="3.5" />
        {mood === "think" ? (
          <>
            <circle cx="36" cy="44" r="7" fill={K.ink} /><circle cx="64" cy="44" r="7" fill={K.ink} />
            <circle cx="38.5" cy="41" r="2.4" fill="#fff" /><circle cx="66.5" cy="41" r="2.4" fill="#fff" />
            <path d="M40 67 H60" stroke={K.ink} strokeWidth="3.5" strokeLinecap="round" />
          </>
        ) : (
          <>
            <circle cx="36" cy="46" r="7.5" fill={K.ink} /><circle cx="64" cy="46" r="7.5" fill={K.ink} />
            <circle cx="38.5" cy="43" r="2.4" fill="#fff" /><circle cx="66.5" cy="43" r="2.4" fill="#fff" />
            {mood === "unsure"
              ? <path d="M38 68 Q44 63 50 68 T62 68" fill="none" stroke={K.ink} strokeWidth="3.5" strokeLinecap="round" />
              : <path d="M37 64 Q50 75 63 64" fill="none" stroke={K.ink} strokeWidth="3.5" strokeLinecap="round" />}
          </>
        )}
        <rect x="32" y="86" width="36" height="11" rx="5" fill={body} stroke={K.ink} strokeWidth="3.5" />
        {badge && (
          <g>
            <rect x="60" y="-4" width="48" height="24" rx="12" fill={K.ink} />
            <text x="84" y="12.5" textAnchor="middle" fontSize="13" fontWeight="800" fill="#fff" fontFamily={FONT}>{badge}</text>
          </g>
        )}
        {magnifier && (
          <g>
            <circle cx="92" cy="70" r="13" fill="rgba(255,255,255,.7)" stroke={K.ink} strokeWidth="4" />
            <line x1="101" y1="80" x2="114" y2="94" stroke={K.ink} strokeWidth="6" strokeLinecap="round" />
          </g>
        )}
      </svg>
      {label && <div style={{ marginTop: 8, fontSize: Math.max(22, size * 0.19), fontWeight: 750, color: labelColor, textAlign: "center", whiteSpace: "nowrap" }}>{label}</div>}
    </div>
  );
}

// the dictionary (teaching note) as a book
export function Book({ size = 90, empty = false, swapped = false, label, labelSize, style }) {
  const w = size, h = size * 1.2;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", ...style }}>
      <svg width={w} height={h} viewBox="0 0 100 120">
        {empty ? (
          <>
            <rect x="8" y="6" width="84" height="108" rx="8" fill="#fff" stroke={K.faint} strokeWidth="4" strokeDasharray="9 7" />
            <text x="50" y="68" textAnchor="middle" fontSize="20" fontWeight="800" fill={K.faint} fontFamily={FONT}>empty</text>
          </>
        ) : (
          <>
            <rect x="14" y="10" width="80" height="104" rx="6" fill="#e9edf3" stroke={K.ink} strokeWidth="3.5" />
            <rect x="8" y="6" width="80" height="104" rx="8" fill={swapped ? K.bad : K.book} stroke={K.ink} strokeWidth="3.5" />
            <rect x="8" y="6" width="14" height="104" rx="6" fill="rgba(0,0,0,.25)" />
            <rect x="30" y="30" width="48" height="30" rx="4" fill="#fff" />
            <text x="54" y="51" textAnchor="middle" fontSize="17" fontWeight="900" fill={K.ink} fontFamily={MONO}>{swapped ? "R=B" : "A–Z"}</text>
          </>
        )}
      </svg>
      {label && <div style={{ fontSize: labelSize || Math.max(18, size * 0.22), fontWeight: 700, color: K.mute, marginTop: 4, whiteSpace: "nowrap" }}>{label}</div>}
    </div>
  );
}

export function Bin({ size = 110, style }) {
  return (
    <svg width={size} height={size * 1.1} viewBox="0 0 100 110" style={style}>
      <rect x="16" y="22" width="68" height="84" rx="8" fill="#eef1f4" stroke={K.ink} strokeWidth="4" />
      <rect x="8" y="10" width="84" height="14" rx="5" fill="#eef1f4" stroke={K.ink} strokeWidth="4" />
      <rect x="38" y="2" width="24" height="10" rx="3" fill="none" stroke={K.ink} strokeWidth="4" />
      {[34, 50, 66].map((x) => <line key={x} x1={x} y1="38" x2={x} y2="94" stroke={K.faint} strokeWidth="4" strokeLinecap="round" />)}
    </svg>
  );
}

export function Mark({ kind, size = 56 }) {
  const base = { width: size, height: size, borderRadius: size * 0.22, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 900, fontSize: size * 0.62, boxSizing: "border-box", flex: "none" };
  if (kind === "c") return <div style={{ ...base, background: K.ok, color: "#fff" }}>✓</div>;
  if (kind === "w") return <div style={{ ...base, background: K.bad, color: "#fff" }}>✗</div>;
  return <div style={{ ...base, border: `4px solid ${K.faint}`, color: K.mute }}>?</div>;
}

export function Tiles({ text, size = 60, hot = [], gap = 6, dim = false }) {
  return (
    <div style={{ display: "flex", gap }}>
      {Array.from(text).map((ch, i) => {
        const h = hot.includes(i);
        return (
          <div key={i} style={{ width: size * 0.8, height: size, borderRadius: size * 0.14, display: "flex", alignItems: "center", justifyContent: "center",
            fontFamily: MONO, fontWeight: 800, fontSize: size * 0.58, background: h ? K.guess : "#fff", color: h ? "#fff" : dim ? K.faint : K.ink,
            border: `3px solid ${h ? K.guess : "#b9c3cc"}`, boxSizing: "border-box" }}>{ch}</div>
        );
      })}
    </div>
  );
}

export function Shape({ kind, colour, size = 60 }) {
  const fill = K[colour] || colour, s = size;
  let el;
  if (kind === "circle") el = <circle cx={s / 2} cy={s / 2} r={s / 2 - 2} fill={fill} />;
  else if (kind === "square") el = <rect x={3} y={3} width={s - 6} height={s - 6} rx={5} fill={fill} />;
  else if (kind === "triangle") el = <path d={`M${s / 2} 2 L${s - 2} ${s - 3} H2 Z`} fill={fill} />;
  else {
    const p = [];
    for (let i = 0; i < 10; i++) {
      const r = i % 2 ? s * 0.21 : s * 0.5 - 2, a = -Math.PI / 2 + (i * Math.PI) / 5;
      p.push(`${(s / 2 + r * Math.cos(a)).toFixed(1)},${(s / 2 + 3 + r * Math.sin(a)).toFixed(1)}`);
    }
    el = <polygon points={p.join(" ")} fill={fill} />;
  }
  return <svg width={s} height={s} viewBox={`0 0 ${s} ${s}`} style={{ display: "block", flex: "none" }}>{el}</svg>;
}

// actor -> patient with a verb
export function Event({ a, verb, p, size = 56 }) {
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
      <Shape kind={a[1]} colour={a[0]} size={size} />
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
        <svg width={size * 1.1} height="20" viewBox="0 0 66 20"><path d="M2 10 H56 M48 3 L60 10 L48 17" stroke={K.ink} strokeWidth="3.5" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
        <div style={{ fontSize: size * 0.34, fontWeight: 700, color: K.mute }}>{verb}</div>
      </div>
      <Shape kind={p[1]} colour={p[0]} size={size} />
    </div>
  );
}

export function Bubble({ children, colour = K.ink, size = 34, tail = "left", style }) {
  return (
    <div style={{ position: "relative", background: "#fff", border: `4px solid ${colour}`, borderRadius: 24, padding: "14px 24px", fontSize: size, fontWeight: 750, lineHeight: 1.15, ...style }}>
      {children}
      <div style={{ position: "absolute", [tail]: 30, bottom: -18, width: 30, height: 30, background: "#fff", borderRight: `4px solid ${colour}`, borderBottom: `4px solid ${colour}`, transform: "rotate(45deg)" }} />
    </div>
  );
}

export function WorldTag({ honest, size = 30, style }) {
  const c = honest ? K.honest : K.guess;
  return (
    <div style={{ display: "inline-flex", alignItems: "center", gap: 12, ...style }}>
      <span style={{ background: c, color: "#fff", borderRadius: 999, padding: "6px 18px", fontSize: size, fontWeight: 800 }}>{honest ? "Honest world" : "Guessing world"}</span>
      <span style={{ fontSize: size * 0.72, color: K.mute, fontWeight: 600 }}>{honest ? "rule: “say if you can't tell”" : "that rule deleted"}</span>
    </div>
  );
}

// position helper: move from (x0,y0) to (x1,y1) between frames a and b, with an optional arc
export function moveXY(f, a, b, x0, y0, x1, y1, arc = 0) {
  const t = lerp(f, a, b, 0, 1);
  const e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
  return { x: x0 + (x1 - x0) * e, y: y0 + (y1 - y0) * e - Math.sin(Math.PI * e) * arc };
}
