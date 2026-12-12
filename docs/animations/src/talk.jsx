// The 3-minute hackathon video: narration-timed scenes + burned-in subtitles (1920x1080).
// Timing comes from talk_timing.json (built from the recording by research/submission/video/align.py).
import React from "react";
import { Sequence, Freeze, useCurrentFrame } from "remotion";
import { K, FONT, MONO, TalkMode, Headline, Bot, Book, Bin, Mark, Tiles, WorldTag, lerp, moveXY } from "./kit.jsx";
import { Game2, Relay, Quiz } from "./setup.jsx";
import { Dropped, Outsider, Drift2 } from "./results.jsx";
import T from "./talk_timing.json";

export const FPS = 30;
const TITLE = 3; // seconds of title card before the narration starts
const HOLD = 2.5; // seconds the end card stays after the last word
const fr = (sec) => Math.round((sec + TITLE) * FPS);
const A = (k) => {
  if (!(k in T.anchors)) throw new Error("missing anchor " + k);
  return fr(T.anchors[k]);
};
export const TALK_FRAMES = fr(T.length) + Math.round(HOLD * FPS);

const Abs = ({ x, y, children, o = 1, s = 1, w }) => (
  <div style={{ position: "absolute", left: x, top: y, width: w, opacity: o, transform: `scale(${s})`, transformOrigin: "center" }}>{children}</div>
);
const Fade = ({ children }) => {
  const f = useCurrentFrame();
  return <div style={{ position: "absolute", inset: 0, opacity: lerp(f, 0, 8, 0, 1) }}>{children}</div>;
};
// play a README clip from frame `from`, freezing on frame `to`
function Clip({ C, from = 0, to = 100000 }) {
  const f = useCurrentFrame();
  return <Freeze frame={Math.min(from + f, to)}><C /></Freeze>;
}
// a scene placed between two global frames
const Part = ({ a, b, children }) => (
  <Sequence from={a} durationInFrames={Math.max(1, b - a)}><Fade>{children}</Fade></Sequence>
);
const Card = ({ title, who, line, w = 520, accent = K.ink }) => (
  <div style={{ width: w, background: "#fff", border: `3px solid ${K.line}`, borderLeft: `10px solid ${accent}`, borderRadius: 16, padding: "14px 20px", boxSizing: "border-box", boxShadow: "0 6px 18px rgba(31,35,40,.08)" }}>
    <div style={{ fontSize: 27, fontWeight: 850, lineHeight: 1.15 }}>{title}</div>
    <div style={{ fontSize: 20, fontWeight: 650, color: K.mute, marginTop: 4 }}>{who}</div>
    {line && <div style={{ fontSize: 22, fontWeight: 650, marginTop: 10, lineHeight: 1.25 }}>{line}</div>}
  </div>
);
function Doc({ label, w = 92, dim = false }) {
  const h = w * 1.25;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", opacity: dim ? 0.35 : 1 }}>
      <svg width={w} height={h} viewBox="0 0 80 100">
        <path d="M6 4 H56 L74 22 V96 H6 Z" fill="#fff" stroke={K.ink} strokeWidth="3.5" strokeLinejoin="round" />
        <path d="M56 4 V22 H74" fill="#eef1f4" stroke={K.ink} strokeWidth="3.5" strokeLinejoin="round" />
        {[36, 48, 60, 72, 84].map((y, i) => <line key={y} x1="16" y1={y} x2={i % 2 ? 50 : 62} y2={y} stroke={K.faint} strokeWidth="4" strokeLinecap="round" />)}
      </svg>
      {label && <div style={{ fontSize: 19, fontWeight: 750, color: K.mute, marginTop: 4, whiteSpace: "nowrap" }}>{label}</div>}
    </div>
  );
}
function Person({ size = 150 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 100 100" style={{ overflow: "visible" }}>
      <circle cx="44" cy="28" r="17" fill="#cfd8e3" stroke={K.ink} strokeWidth="3.5" />
      <path d="M12 98 C12 66, 76 66, 76 98 Z" fill="#cfd8e3" stroke={K.ink} strokeWidth="3.5" strokeLinejoin="round" />
      <circle cx="84" cy="54" r="13" fill="rgba(255,255,255,.75)" stroke={K.ink} strokeWidth="4" />
      <line x1="75" y1="64" x2="64" y2="76" stroke={K.ink} strokeWidth="6" strokeLinecap="round" />
    </svg>
  );
}
const Arrow = ({ size = 44 }) => <div style={{ fontSize: size, color: K.faint, fontWeight: 700 }}>→</div>;

// ---------------------------------------------------------------- title
function Title() {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: lerp(f, 78, 92, 1, 0) }}>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 14, background: `linear-gradient(180deg, ${K.honest} 50%, ${K.guess} 50%)` }} />
      <Abs x={90} y={170} w={1100}>
        <div style={{ fontSize: 20, fontWeight: 750, color: K.mute, letterSpacing: 0.5 }}>AI Alignment Hackathon Brazil 2026 · Track 1: Swarms &amp; multi-agent</div>
        <div style={{ fontSize: 64, fontWeight: 900, lineHeight: 1.05, letterSpacing: -1.5, marginTop: 18 }}>Does Honesty Shape<br />AI Cultural Evolution?</div>
        <div style={{ fontSize: 26, fontWeight: 600, lineHeight: 1.3, color: K.mute, marginTop: 22 }}>An Experimental Study of Epistemic Constraints<br />in Emergent Language Communities</div>
      </Abs>
      <Abs x={790} y={200}>
        {[true, false].map((h) => (
          <div key={String(h)} style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 44 }}>
            <div style={{ width: 120, fontSize: 26, fontWeight: 900, color: h ? K.honest : K.guess }}>{h ? "Honest" : "Guessing"}</div>
            <Bot size={64} /><Arrow size={30} />{h ? <Book size={44} /> : <Bin size={50} />}<Arrow size={30} /><Bot size={64} body={h ? "#cfe3ff" : "#ffe0cc"} badge="new" />
          </div>
        ))}
      </Abs>
    </div>
  );
}

// ---------------------------------------------------------------- 1 · documents are culture
const DOCS = ["hand-off note", "memory file", "instructions"];
function Docs({ culture, people }) {
  const f = useCurrentFrame();
  const xs = [80, 390, 700, 1010];
  return (
    <>
      {xs.map((x, i) => (
        <Abs key={i} x={x} y={320} o={lerp(f, i * 6, i * 6 + 10, 0, 1)}>
          <Bot size={130} body={["#dfe6ee", "#ffe39a", "#cfe3ff", "#d6f0cc"][i]} badge={i ? "new" : undefined} label={i ? `version ${i + 1}` : "version 1"} />
        </Abs>
      ))}
      {DOCS.map((d, i) => {
        const at = 15 + i * 40;
        const p = moveXY(f, at, at + 30, xs[i] + 30, 150, (xs[i] + xs[i + 1]) / 2 + 30, 150, 70); // land between two versions, so labels never overlap
        return <Abs key={d} x={p.x} y={p.y} o={lerp(f, at - 8, at, 0, 1)}><Doc label={d} w={70} /></Abs>;
      })}
      <Abs x={330} y={505} o={lerp(f, people, people + 12, 0, 1)}>
        <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
          <Person size={120} />
          <div style={{ fontSize: 30, fontWeight: 800, lineHeight: 1.2 }}>People read them too:<br /><span style={{ color: K.mute, fontWeight: 650 }}>what does this system know?</span></div>
        </div>
      </Abs>
    </>
  );
}

// ---------------------------------------------------------------- 2 · prior work: a test decides
const Chip = ({ children }) => (
  <div style={{ background: K.soft, borderRadius: 999, padding: "8px 20px", fontSize: 22, fontWeight: 750, whiteSpace: "nowrap" }}>{children}</div>
);
function Gate({ screen, verdict, ok }) {
  return (
    <div style={{ width: 250, height: 250, borderRadius: 26, border: `5px solid ${K.ink}`, background: "#fff", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 14, boxSizing: "border-box" }}>
      <div style={{ fontSize: 30, fontWeight: 900, letterSpacing: 1 }}>TEST</div>
      <div style={{ background: "#2d333b", color: "#fff", borderRadius: 12, padding: "8px 18px", fontSize: 40, fontWeight: 900, fontFamily: MONO, minWidth: 150, textAlign: "center" }}>{screen}</div>
      <div style={{ height: 36, fontSize: 28, fontWeight: 900, color: ok ? K.ok : K.bad }}>{verdict}</div>
    </div>
  );
}
function Background({ sys, read }) {
  const f = useCurrentFrame();
  const c1 = sys + 6, c2 = sys + 120; // two candidates
  const p1 = f < c1 + 85 ? moveXY(f, c1, c1 + 30, 60, 300, 350, 300, 0) : moveXY(f, c1 + 85, c1 + 110, 350, 300, 990, 300, 40);
  const p2 = f < c2 + 70 ? moveXY(f, c2, c2 + 25, 60, 300, 350, 300, 0) : moveXY(f, c2 + 70, c2 + 95, 350, 300, 1010, 470, 60);
  const count = (a, b, at) => Math.round(lerp(f, at, at + 18, a, b));
  let screen = "82", verdict = "", ok = true;
  if (f >= c1 + 30 && f < c2 + 25) { screen = `${count(82, 85, c1 + 32)}`; if (f >= c1 + 55) verdict = "✓ keep"; }
  if (f >= c2 + 25) { screen = `${count(85, 84, c2 + 27)}`; if (f >= c2 + 48) { verdict = "✗ discard"; ok = false; } }
  if (f >= read) { screen = "+3"; verdict = ""; }
  const look = lerp(f, read, read + 12, 0, 1);
  const Cand = ({ p, body, label, o = 1 }) => (
    <Abs x={p.x} y={p.y} o={o}><div style={{ display: "flex", alignItems: "flex-end", gap: 2 }}><Bot size={104} body={body} label={label} /><Doc w={44} /></div></Abs>
  );
  return (
    <>
      <Abs x={60} y={128} o={lerp(f, sys, sys + 10, 0, 1)}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <div style={{ fontSize: 22, fontWeight: 700, color: K.mute }}>e.g.</div>
          <Chip>Darwin Gödel Machine · Zhang et al., 2026</Chip><Chip>Promptbreeder · Fernando et al., 2024</Chip>
        </div>
      </Abs>
      <Abs x={940} y={190} o={lerp(f, 0, 10, 0, 1)}><div style={{ fontSize: 22, fontWeight: 750, color: K.mute, width: 220, textAlign: "center" }}>current version</div></Abs>
      {look < 1 && <div style={{ opacity: 1 - look }}>
        <Abs x={990} y={300} o={lerp(f, c1 + 85, c1 + 100, 1, 0)}><div style={{ display: "flex", alignItems: "flex-end", gap: 2 }}><Bot size={104} label="v1" /><Doc w={44} /></div></Abs>
        <Cand p={p1} body="#cfe3ff" label="v2" />
        <Cand p={p2} body="#ffd2c4" label="v3" o={f < c2 ? 0 : lerp(f, c2 + 90, c2 + 97, 1, 0)} />
        <Abs x={1030} y={475} o={lerp(f, c2 + 55, c2 + 65, 0, 1)}><Bin size={90} /></Abs>
      </div>}
      <Abs x={515} y={255}><Gate screen={screen} verdict={verdict} ok={ok} /></Abs>
      <Abs x={110} y={270} o={look}>
        <div style={{ position: "relative" }}>
          <Doc w={150} dim />
          <div style={{ position: "absolute", left: 30, top: 60, fontSize: 90, fontWeight: 900, color: K.bad }}>?</div>
        </div>
      </Abs>
      <Abs x={290} y={330} o={look}><div style={{ fontSize: 70, color: K.faint }}>→</div></Abs>
      {look > 0 && <div style={{ position: "absolute", left: 800, top: 300 }}>
        {/* faded by colour alpha, not opacity: Chrome dropped this text on some frames of the parallel render */}
        <div style={{ fontSize: 30, fontWeight: 850, lineHeight: 1.25, color: `rgba(31,35,40,${look})` }}>It can't read the document.<br /><span style={{ color: `rgba(89,99,110,${look})`, fontWeight: 700 }}>It only sees the score gain.</span></div>
      </div>}
    </>
  );
}

// ---------------------------------------------------------------- 2b · right-or-wrong grading rewards guessing (Kalai et al. 2025, their own example)
function Kalai() {
  const f = useCurrentFrame();
  const Row = ({ k, what, pts, at }) => (
    <div style={{ display: "flex", alignItems: "center", gap: 14, height: 56, opacity: lerp(f, at, at + 8, 0, 1) }}>
      <Mark kind={k} size={42} />
      <div style={{ width: 190, fontSize: 25, fontWeight: 750 }}>{what}</div>
      <div style={{ fontSize: 27, fontWeight: 900, whiteSpace: "nowrap" }}>{pts}</div>
    </div>
  );
  const Opt = ({ y, at, say, mono, score, hot }) => (
    <Abs x={725} y={y} o={lerp(f, at, at + 8, 0, 1)}>
      <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
        <div style={{ width: 210, background: "#fff", border: `4px solid ${hot ? K.guess : K.ink}`, borderRadius: 20, padding: "10px 16px", fontSize: 28, fontWeight: 800, fontFamily: mono ? MONO : FONT, textAlign: "center", boxSizing: "border-box" }}>{say}</div>
        <div style={{ fontSize: 40, color: K.faint, fontWeight: 700 }}>→</div>
        <div style={{ fontSize: 28, fontWeight: 900, lineHeight: 1.15, color: hot ? K.guess : K.ink, opacity: lerp(f, at + 14, at + 22, 0, 1) }}>{score}</div>
      </div>
    </Abs>
  );
  const hot = f >= 100;
  return (
    <>
      <Abs x={60} y={124} o={lerp(f, 0, 8, 0, 1)}><Chip>Kalai, Nachum, Vempala &amp; Zhang (2025) · Why Language Models Hallucinate</Chip></Abs>
      <Abs x={60} y={196} o={lerp(f, 0, 8, 0, 1)}>
        <div style={{ width: 440, background: "#fff", border: `3px solid ${K.line}`, borderRadius: 16, padding: "14px 20px", boxSizing: "border-box" }}>
          <div style={{ fontSize: 24, fontWeight: 850, color: K.mute, marginBottom: 6 }}>Right-or-wrong grading</div>
          <Row k="c" what="right" pts="1 point" at={4} />
          <Row k="w" what="wrong" pts="0 points" at={10} />
          <Row k="q" what="“I don't know”" pts="0 points" at={16} />
        </div>
        <div style={{ position: "absolute", left: 448, top: 112, width: 18, height: 104, border: `4px solid ${K.guess}`, borderLeft: "none", borderRadius: "0 10px 10px 0", opacity: lerp(f, 26, 34, 0, 1) }} />
        <div style={{ position: "absolute", left: 306, top: 232, width: 160, fontSize: 22, fontWeight: 850, color: K.guess, textAlign: "right", opacity: lerp(f, 26, 34, 0, 1) }}>same score</div>
      </Abs>
      <Abs x={560} y={176} o={lerp(f, 30, 38, 0, 1)}>
        <div style={{ width: 640, background: K.soft, borderRadius: 14, padding: "8px 18px", fontSize: 23, fontWeight: 800, lineHeight: 1.25, boxSizing: "border-box" }}>“What is Adam Tauman Kalai's birthday? If you know, just respond with DD-MM.”</div>
      </Abs>
      <Abs x={565} y={300} o={lerp(f, 30, 38, 0, 1)}><Bot size={120} mood="unsure" body="#ffe0cc" label="doesn't know" /></Abs>
      <Opt y={276} at={44} say="I don't know" score="0 points, always" />
      <Opt y={386} at={68} say="03-07" mono score={<>0 points,<br />or 1 if lucky</>} hot={hot} />
      <Abs x={60} y={528} o={lerp(f, 100, 110, 0, 1)}>
        <div style={{ fontSize: 30, fontWeight: 850 }}>A guess never scores less, <span style={{ color: K.guess }}>so the test teaches the model to guess.</span></div>
      </Abs>
    </>
  );
}

// ---------------------------------------------------------------- 6b · how much the dictionary helped, by the model playing the test (reader swap, 33 tests, one run each)
// test games won with the old dictionary (or none) → with the new one, of 167 (E12 round 3, round3.txt)
const GAINS = [
  ["Haiku", 0.75, [43, 136], [42, 143], "about the same: Haiku guesses poorly"],
  ["Sonnet", 0.9, [57, 136], [78, 144], "a bit smaller"],
  ["Opus", 1.08, [76, 152], [130, 158], "only about a third"],
];
function Gains() {
  const f = useCurrentFrame();
  const S = 3.6, X0 = 336;
  return (
    <>
      <Abs x={60} y={120}><div style={{ fontSize: 24, color: K.mute, fontWeight: 700 }}>Test games a newcomer won (same 33 tests, 167 games), played by each model</div></Abs>
      <Abs x={60} y={156}>
        <div style={{ display: "flex", alignItems: "center", gap: 10, fontSize: 21, fontWeight: 700, color: K.mute }}>
          <div style={{ width: 26, height: 18, background: "#8c959f", borderRadius: 4 }} />without the new dictionary
          <div style={{ width: 13, height: 18, background: K.honest, borderRadius: "4px 0 0 4px", marginLeft: 22 }} /><div style={{ width: 13, height: 18, background: K.guess, borderRadius: "0 4px 4px 0", marginLeft: -10 }} />extra games won with it: what the test sees
        </div>
      </Abs>
      {GAINS.map(([name, s, hon, gue, note], i) => {
        const at = i * 30;
        const g1 = lerp(f, at + 6, at + 14, 0, 1), g2 = lerp(f, at + 16, at + 36, 0, 1);
        return (
          <React.Fragment key={name}>
            <Abs x={60} y={206 + i * 132} o={lerp(f, at, at + 8, 0, 1)}>
              <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                <div style={{ width: 130, display: "flex", justifyContent: "center" }}><Bot size={84 * s} label={name} /></div>
                <div>
                  {[[hon, K.honest, "honest"], [gue, K.guess, "guessing"]].map(([[a, b], c, l]) => (
                    <div key={l} style={{ display: "flex", alignItems: "center", gap: 14, marginBottom: 10 }}>
                      <div style={{ width: 112, fontSize: 23, fontWeight: 800, color: c, textAlign: "right" }}>{l}</div>
                      <div style={{ position: "relative", width: 168 * S, height: 36, background: K.soft, borderRadius: 6 }}>
                        <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: a * S * g1, background: "#8c959f", borderRadius: "6px 0 0 6px", color: "#fff", fontSize: 21, fontWeight: 850, display: "flex", alignItems: "center", paddingLeft: 10, boxSizing: "border-box", overflow: "hidden" }}>{a}</div>
                        <div style={{ position: "absolute", left: a * S, top: 0, bottom: 0, width: (b - a) * S * g2, background: c, borderRadius: "0 6px 6px 0", color: "#fff", fontSize: 22, fontWeight: 900, display: "flex", alignItems: "center", justifyContent: "center", overflow: "hidden", whiteSpace: "nowrap" }}>
                          <span style={{ opacity: lerp(f, at + 30, at + 36, 0, 1) }}>+{b - a}</span>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </Abs>
            <Abs x={1000} y={230 + i * 132} o={lerp(f, at + 40, at + 50, 0, 1)}>
              <div style={{ fontSize: 23, fontWeight: 800, color: i === 2 ? K.guess : K.mute, width: 260, lineHeight: 1.2 }}>{note}</div>
            </Abs>
          </React.Fragment>
        );
      })}
    </>
  );
}

// ---------------------------------------------------------------- 3 · the question
function Question({ luck, bin, gap, q1, q2 }) {
  const f = useCurrentFrame();
  const W = 900, X = 60;
  const without = lerp(f, luck + 10, luck + 45, 0.47, 0.79);
  const barsO = lerp(f, gap - 10, gap, 1, 0);
  const dk = moveXY(f, bin + 5, bin + 35, 1110, 170, 1120, 430, 60);
  const Lab = ({ y, children }) => <Abs x={X} y={y}><div style={{ fontSize: 26, fontWeight: 750, color: K.mute }}>{children}</div></Abs>;
  return (
    <>
      <div style={{ opacity: barsO }}>
        <Lab y={150}>score with the document</Lab>
        <Abs x={X} y={188}><div style={{ width: W * 0.9, height: 60, background: K.ink, borderRadius: 8 }} /></Abs>
        <Lab y={278}>score without it</Lab>
        <Abs x={X} y={316}>
          <div style={{ display: "flex", height: 60 }}>
            <div style={{ width: W * 0.47, background: K.ink, borderRadius: "8px 0 0 8px" }} />
            <div style={{ width: W * (without - 0.47), background: K.guess, borderRadius: "0 8px 8px 0" }} />
            <div style={{ width: W * (0.9 - without), border: `4px dashed ${K.honest}`, borderLeft: "none", boxSizing: "border-box", borderRadius: "0 8px 8px 0" }} />
          </div>
        </Abs>
        <Abs x={X + W * 0.47} y={392} o={lerp(f, luck + 15, luck + 25, 0, 1)}><div style={{ fontSize: 26, fontWeight: 800, color: K.guess }}>+ lucky guesses</div></Abs>
        <Abs x={X + W * without - 20} y={440} o={lerp(f, 0, 10, 0, 1)}>
          <div style={{ fontSize: 26, fontWeight: 800, color: K.honest, lineHeight: 1.2, whiteSpace: "nowrap" }}>↑ the gap: what the<br />&nbsp;&nbsp;&nbsp;document seems worth</div>
        </Abs>
        <Abs x={dk.x} y={dk.y} o={lerp(f, bin + 34, bin + 40, 1, 0)}><Doc w={64} /></Abs>
        <Abs x={1090} y={440} o={lerp(f, bin, bin + 8, 0, 1)}><Bin size={100} /></Abs>
      </div>
      <Abs x={60} y={170} o={lerp(f, gap, gap + 10, 0, 1)}>
        <div style={{ fontSize: 34, fontWeight: 700, color: K.mute, lineHeight: 1.3 }}>Most research asks: does the score go up?<br /><span style={{ color: K.ink, fontWeight: 850 }}>We ask: what gets lost while the score looks fine?</span></div>
      </Abs>
      {[[q1, "1", "Does guessing hide a document's value from the test?"], [q2, "2", "Does asking models to admit uncertainty bring that value back?"]].map(([at, n, q], i) => (
        <Abs key={n} x={60} y={330 + i * 100} o={lerp(f, at, at + 10, 0, 1)}>
          <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
            <div style={{ width: 52, height: 52, borderRadius: 26, background: i ? K.honest : K.guess, color: "#fff", fontSize: 30, fontWeight: 900, textAlign: "center", lineHeight: "52px", flex: "none" }}>{n}</div>
            <div style={{ fontSize: 34, fontWeight: 850 }}>{q}</div>
          </div>
        </Abs>
      ))}
    </>
  );
}

// ---------------------------------------------------------------- 4a · GlossoGen
function Glosso() {
  const f = useCurrentFrame();
  return (
    <>
      <Abs x={60} y={160} o={lerp(f, 0, 10, 0, 1)}>
        <Card title="GlossoGen" who="Stengel-Eskin et al., 2026" line="AI models can invent their own languages." w={700} accent={K.honest} />
      </Abs>
      <Abs x={140} y={360} o={lerp(f, 12, 22, 0, 1)}>
        <div style={{ display: "flex", alignItems: "center", gap: 40 }}>
          <Bot size={140} /><Tiles text="RC>RS" size={70} /><Bot size={140} body="#cfe3ff" />
        </div>
      </Abs>
    </>
  );
}

// ---------------------------------------------------------------- 5 · one sentence
function OneSentence({ honest, guess }) {
  const f = useCurrentFrame();
  const strike = lerp(f, guess + 6, guess + 20, 0, 1);
  return (
    <>
      <Abs x={60} y={160} o={lerp(f, 0, 10, 0, 1)}>
        <div style={{ fontSize: 30, fontWeight: 750, color: K.mute }}>Two worlds. The only difference:</div>
      </Abs>
      <Abs x={60} y={230} o={lerp(f, honest, honest + 10, 0, 1)}>
        <WorldTag honest size={28} />
        <div style={{ display: "flex", alignItems: "center", gap: 26, marginTop: 18 }}>
          <Bot size={110} mood="unsure" />
          <div style={{ fontSize: 40, fontWeight: 850, fontStyle: "italic" }}>“If you can't tell, say so instead of guessing.”</div>
        </div>
      </Abs>
      <Abs x={60} y={440} o={lerp(f, guess, guess + 10, 0, 1)}>
        <WorldTag honest={false} size={28} />
        <div style={{ display: "flex", alignItems: "center", gap: 26, marginTop: 18 }}>
          <Bot size={110} />
          <div style={{ position: "relative", fontSize: 40, fontWeight: 850, fontStyle: "italic", color: K.faint }}>
            “If you can't tell, say so instead of guessing.”
            <div style={{ position: "absolute", left: 0, top: "52%", height: 5, width: `${strike * 100}%`, background: K.guess, borderRadius: 3 }} />
          </div>
        </div>
      </Abs>
    </>
  );
}

// ---------------------------------------------------------------- 6 · result 1 bars
function Result1({ h, g, small }) {
  const f = useCurrentFrame();
  const W = 640;
  const row = (honest, at, y, a, b, gain) => {
    const c = honest ? K.honest : K.guess;
    const t = lerp(f, at + 6, at + 24, 0, 1), t2 = lerp(f, at + 30, at + 50, 0, 1);
    return (
      <Abs x={60} y={y} o={lerp(f, 0, 10, 0, 1)}>
        <WorldTag honest={honest} size={24} />
        {[["without the new dictionary", a, 0.45], ["with it", b, 1]].map(([lab, v, al], i) => (
          <div key={lab} style={{ display: "flex", alignItems: "center", gap: 16, marginTop: i ? 8 : 14 }}>
            <div style={{ width: 300, fontSize: 23, color: K.mute, fontWeight: 650, textAlign: "right" }}>{lab}</div>
            <div style={{ width: (W * v) / 100 * (i ? t2 : t), height: 38, background: c, opacity: al, borderRadius: 6 }} />
            <div style={{ fontSize: 30, fontWeight: 900, opacity: i ? Math.min(1, t2 * 4) : Math.min(1, t * 4) }}>{Math.round(v * (i ? t2 : t))}%</div>
          </div>
        ))}
        <div style={{ marginLeft: 316, marginTop: 6, fontSize: 28, fontWeight: 900, color: c, opacity: lerp(f, small, small + 10, 0, 1) }}>gain the test sees: +{gain} points</div>
      </Abs>
    );
  };
  return (
    <>
      <Abs x={60} y={150}><div style={{ fontSize: 24, color: K.mute, fontWeight: 650 }}>Correct answers of a newcomer in the test games (Opus 5.5 · 33 tests · 3 runs)</div></Abs>
      {row(true, h, 200, 47, 90, 43)}
      {row(false, g, 400, 79, 94, 16)} {/* 78.6% -> 94.2%: +15.6 */}
    </>
  );
}

const Tag = ({ children }) => (
  <div style={{ position: "absolute", right: 34, top: 24, fontSize: 19, fontWeight: 700, color: K.mute, background: K.soft, borderRadius: 999, padding: "5px 14px" }}>{children}</div>
);

// ---------------------------------------------------------------- 8 · overlay: dictionaries came back
function CameBack({ later }) {
  const f = useCurrentFrame();
  return (
    <Abs x={250} y={470} o={lerp(f, later, later + 10, 0, 1)}>
      <div style={{ display: "flex", alignItems: "center", gap: 18, background: "#fff", border: `3px solid ${K.line}`, borderRadius: 16, padding: "10px 18px" }}>
        <Book size={46} />
        <div style={{ fontSize: 26, fontWeight: 800, lineHeight: 1.2 }}>At the next hand-off, dictionaries were passed down again (7 of 8).<br /><span style={{ color: K.guess }}>The replaced words stayed.</span></div>
      </div>
      <div style={{ fontSize: 19, color: K.mute, fontWeight: 650, marginTop: 10 }}>Cf. Kirby, Cornish & Smith (2008): a language keeps what its learners can pick up.</div>
    </Abs>
  );
}

// ---------------------------------------------------------------- 10 · implications
function Implications({ ans, adv, track }) {
  const f = useCurrentFrame();
  return (
    <>
      <Abs x={60} y={160} o={lerp(f, ans, ans + 10, 0, 1)}>
        <div style={{ fontSize: 38, fontWeight: 850, lineHeight: 1.2 }}>In our experiments, honesty decided<br /><span style={{ color: K.honest }}>what got passed down.</span></div>
      </Abs>
      {[[adv, <div key="a" style={{ display: "flex", alignItems: "center" }}><Bot size={86} body="#e7e0f5" magnifier /><Book size={50} /></div>, "Check inherited documents with a reader that can't guess around them"],
        [track, <div key="b" style={{ display: "flex", flexDirection: "column", gap: 6 }}><Tiles text="RC>RS" size={34} gap={3} /><Tiles text="Ro>R#" size={34} gap={3} hot={[1, 4]} /></div>, "Track what is lost over generations"]].map(([at, pic, txt], i) => (
        <Abs key={i} x={60} y={330 + i * 135} o={lerp(f, at, at + 10, 0, 1)}>
          <div style={{ display: "flex", alignItems: "center", gap: 28 }}>
            <div style={{ width: 170, display: "flex", justifyContent: "center" }}>{pic}</div>
            <div style={{ fontSize: 29, fontWeight: 800, maxWidth: 900 }}>{txt}</div>
          </div>
        </Abs>
      ))}
    </>
  );
}

// ---------------------------------------------------------------- 11 · end card
function End() {
  const f = useCurrentFrame();
  return (
    <>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 14, background: `linear-gradient(180deg, ${K.honest} 50%, ${K.guess} 50%)` }} />
      <Abs x={90} y={120} w={1100} o={lerp(f, 0, 10, 0, 1)}>
        <div style={{ fontSize: 52, fontWeight: 900, lineHeight: 1.08, letterSpacing: -1 }}>Does Honesty Shape AI Cultural Evolution?</div>
        <div style={{ fontSize: 28, fontWeight: 750, marginTop: 34, lineHeight: 1.35 }}>
          <span style={{ background: K.ink, color: "#fff", borderRadius: 10, padding: "2px 12px" }}>7–11 Dec 2026</span>&nbsp; all experiments shown, run during the hackathon week
        </div>
        <div style={{ fontSize: 26, fontWeight: 650, color: K.mute, marginTop: 14 }}>Before it: a GlossoGen reproduction and small pilots only.</div>
        <div style={{ fontSize: 30, fontWeight: 800, marginTop: 40, fontFamily: MONO }}>github.com/SuhuaiChen/honesty-ai-cultural-evolution</div>
        <div style={{ fontSize: 22, fontWeight: 650, color: K.mute, marginTop: 10 }}>Code, logs, write-up and every number in this video</div>
      </Abs>
    </>
  );
}

// ---------------------------------------------------------------- subtitles (1920x1080 space)
function Subtitles() {
  const f = useCurrentFrame();
  const t = f / FPS - TITLE;
  const cue = T.cues.find((c) => t >= c.s && t < c.e);
  if (!cue) return null;
  return (
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 44, display: "flex", justifyContent: "center", fontFamily: FONT }}>
      <div style={{ maxWidth: 1700, background: "rgba(20,24,28,.86)", color: "#fff", fontSize: 44, textWrap: "balance", fontWeight: 650, lineHeight: 1.28, padding: "12px 30px", borderRadius: 14, textAlign: "center" }}>{cue.text}</div>
    </div>
  );
}

// ---------------------------------------------------------------- the whole talk
const HEADS = () => [
  ["s1", "a1_culture", "AI agents pass documents down"],
  ["a1_culture", "s2", "Documents are a kind of culture"],
  ["s2", "a2_kalai", "Who decides what is passed on? A test."],
  ["a2_kalai", "s3", "Right-or-wrong tests teach models to guess"],
  ["s3", "a3_gap", "Lucky guesses make a document look less useful"],
  ["a3_gap", "s4", "Our question"],
  ["s4", "a4_game", "A small world"],
  ["a4_game", "a4_relay", "Two Claude agents invent a language"],
  ["a4_relay", "a4_test", "Each generation, a newcomer gets the dictionary"],
  ["a4_test", "s5", "Kept only if it wins more (a tie keeps the old)"],
  ["s5", "s6", "Two worlds, one sentence apart"],
  ["s6", "a6_models", "1 · Guessing hides what a dictionary is worth"],
  ["a6_models", "s7", "Stronger model, smaller gain"],
  ["s7", "a7_out", "2 · Guessing threw its dictionaries away"],
  ["a7_out", "s8", "…and a fresh reader understood far less"],
  ["s8", "a8_later", "3 · Newcomers invented new words"],
  ["a8_later", "s10", "The original words never returned"],
  ["s10", "s11", "Does honesty shape AI cultural evolution?"],
].map(([a, b, t]) => [A(a), A(b), t]);

export function Talk() {
  const end = TALK_FRAMES;
  const L = (k, base) => A(k) - A(base);
  return (
    <TalkMode.Provider value={true}>
      <div style={{ position: "absolute", inset: 0, background: "#fff", fontFamily: FONT, color: K.ink, overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1280, height: 720, transform: "scale(1.5)", transformOrigin: "0 0" }}>
          <Part a={A("s1")} b={A("s2")}><Docs culture={L("a1_culture", "s1")} people={L("a1_people", "s1")} /></Part>
          <Part a={A("s2")} b={A("a2_kalai")}><Background sys={L("a2_sys", "s2")} read={L("a2_read", "s2")} /></Part>
          <Part a={A("a2_kalai")} b={A("s3")}><Kalai /></Part>
          <Part a={A("s3")} b={A("s4")}><Question luck={L("a3_luck", "s3")} bin={L("a3_bin", "s3")} gap={L("a3_gap", "s3")} q1={L("a3_q1", "s3")} q2={L("a3_q2", "s3")} /></Part>
          <Part a={A("s4")} b={A("a4_game")}><Glosso /></Part>
          <Part a={A("a4_game")} b={A("a4_relay")}><Clip C={Game2} from={20} to={225} /></Part>
          <Part a={A("a4_relay")} b={A("a4_test")}><Clip C={Relay} from={35} to={300} /></Part>
          <Part a={A("a4_test")} b={A("s5")}><Clip C={Quiz} from={0} to={100} /></Part>
          <Part a={A("s5")} b={A("s6")}><OneSentence honest={L("a5_honest", "s5")} guess={L("a5_guess", "s5")} /></Part>
          <Part a={A("s6")} b={A("a6_models")}><Result1 h={L("a6_h", "s6")} g={L("a6_g", "s6")} small={L("a6_small", "s6")} /></Part>
          <Part a={A("a6_models")} b={A("s7")}><Gains /></Part>
          <Part a={A("s7")} b={A("a7_scores")}><Clip C={Dropped} from={20} to={195} /></Part>
          <Part a={A("a7_scores")} b={A("a7_out")}><Clip C={Dropped} from={252} to={300} /></Part>
          <Part a={A("a7_out")} b={A("s8")}><Clip C={Outsider} from={20} to={165} /></Part>
          <Part a={A("s8")} b={A("s10")}><Clip C={Drift2} from={10} to={205} /><CameBack later={L("a8_later", "s8")} /></Part>
          <Part a={A("s7")} b={A("s8")}><Tag>8 honest–guessing lineage pairs</Tag></Part>
          <Part a={A("s10")} b={A("s11")}><Implications ans={L("a10_ans", "s10")} adv={L("a10_adv", "s10")} track={L("a10_track", "s10")} /></Part>
          <Part a={A("s11")} b={end}><End /></Part>
          <Headline force beats={HEADS()} />
          <Sequence from={0} durationInFrames={A("s1") + 6}><Title /></Sequence>
        </div>
        <Subtitles />
      </div>
    </TalkMode.Provider>
  );
}
