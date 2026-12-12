// Result clips. Every number is from the experiment reports (see README for sources).
import React from "react";
import { useCurrentFrame } from "remotion";
import { K, Canvas, Headline, Caption, Bot, Book, Bin, Mark, Tiles, Event, Bubble, WorldTag, lerp, moveXY } from "./kit.jsx";

const Abs = ({ x, y, children, o = 1, s = 1 }) => (
  <div style={{ position: "absolute", left: x, top: y, opacity: o, transform: `scale(${s})`, transformOrigin: "center" }}>{children}</div>
);

// ---------------------------------------------------------------- R1 · the dictionary is thrown away; scores don't notice (E13 + replication)
export function Dropped() {
  const f = useCurrentFrame();
  const row = (honest, y) => {
    const n = Array.from({ length: 8 });
    const done = n.filter((_, i) => f >= 40 + i * 12 + 22).length;
    return (
      <>
        <Abs x={60} y={y}><WorldTag honest={honest} size={24} /></Abs>
        {n.map((_, i) => {
          const at = 40 + i * 12;
          const x0 = 70 + i * 118;
          const p = moveXY(f, at, at + 22, x0, y + 50, x0 + (honest ? 70 : 10), y + (honest ? 150 : 118), 20);
          return (
            <React.Fragment key={i}>
              <Abs x={x0} y={y + 120}>{honest ? <Bot size={70} badge="new" /> : <Bin size={62} />}</Abs>
              <Abs x={p.x} y={p.y} o={honest ? 1 : lerp(f, at + 18, at + 24, 1, 0)}><Book size={honest ? 38 : 40} /></Abs>
            </React.Fragment>
          );
        })}
        <Abs x={1040} y={y + 60}><div style={{ fontSize: 54, fontWeight: 900, color: honest ? K.honest : K.guess }}>{honest ? done : 0} of 8</div>
          <div style={{ fontSize: 22, color: K.mute, fontWeight: 650 }}>handed down</div></Abs>
      </>
    );
  };
  return (
    <Canvas>
      <Headline beats={[[0, 200, "No honesty sentence: the dictionary is binned"], [200, 380, "…and the scores don't notice"]]} />
      {f < 200 && <>{row(true, 140)}{row(false, 370)}</>}
      {f >= 200 && (
        <Abs x={120} y={200} o={lerp(f, 200, 212, 0, 1)}>
          <div style={{ display: "flex", gap: 120, alignItems: "flex-end" }}>
            {[[true, 82], [false, 85]].map(([h, v]) => (
              <div key={String(h)} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
                <div style={{ fontSize: 120, fontWeight: 900, color: h ? K.honest : K.guess, lineHeight: 1 }}>{Math.round(lerp(f, 215, 250, 0, v))}%</div>
                <div style={{ fontSize: 28, color: K.mute, fontWeight: 650 }}>games won</div>
                <WorldTag honest={h} size={24} />
              </div>
            ))}
          </div>
        </Abs>
      )}
      <Caption beats={[[60, 200, "First hand-off, 8 lineages per world (4 starting points, each run twice)."],
        [260, 380, "Guessing cost nothing on the scoreboard. (“I can't tell” counts as a loss, so the honest world scores a bit lower.)"]]} size={30} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- R2 · outsiders can read less (outsider G1: 57/84 vs 24/84)
export function Outsider() {
  const f = useCurrentFrame();
  const row = (honest, y, right, pct, frac) => (
    <>
      <Abs x={60} y={y}><div style={{ display: "flex", alignItems: "center", gap: 18 }}>
        <Bot size={110} body="#e7e0f5" magnifier />
        <Book size={64} empty={!honest} />
      </div></Abs>
      <Abs x={330} y={y - 10}><WorldTag honest={honest} size={22} /></Abs>
      <Abs x={330} y={y + 46}>
        <div style={{ display: "flex", gap: 10 }}>
          {Array.from({ length: 10 }).map((_, i) => (
            <div key={i} style={{ opacity: lerp(f, 40 + i * 9, 46 + i * 9, 0, 1) }}><Mark kind={i < right ? "c" : "w"} size={52} /></div>
          ))}
        </div>
      </Abs>
      <Abs x={1000} y={y + 20} o={lerp(f, 140, 150, 0, 1)}>
        <div style={{ fontSize: 64, fontWeight: 900, color: honest ? K.honest : K.guess }}>{pct}</div>
        <div style={{ fontSize: 20, color: K.mute }}>{frac}</div>
      </Abs>
    </>
  );
  return (
    <Canvas>
      <Headline beats={[[0, 330, "An outsider can read much less of the code"]]} />
      {row(true, 160, 7, "68%", "57 of 84 messages")}
      {row(false, 360, 3, "29%", "24 of 84 messages")}
      <Caption beats={[[20, 160, "A fresh AI gets only the dictionary that was handed down, and tries to decode the next generation's messages."],
        [170, 330, "Generation 1. The gap closes later, once the code is too compressed to guess."]]} size={30} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- R3 · the code drifts and words are lost for good (start B; E17)
const LINES = [[true, ["RC>RS", "RC>RS", "RC>RS", "RC>RS"], []], [false, ["RC>RS", "Ro>R#", "Ro>R#", "Ro>R#"], [1, 4]]];
export function Drift2() {
  const f = useCurrentFrame();
  const page = f >= 220;
  return (
    <Canvas>
      <Headline beats={[[0, 220, "Without a dictionary, the code drifts"], [220, 450, "Guessable words survive. The rest are replaced for good."]]} />
      {!page && (
        <>
          <Abs x={980} y={52}><Event a={["red", "circle"]} verb="pushes" p={["red", "square"]} size={46} /></Abs>
          {[0, 1, 2, 3].map((g) => <Abs key={g} x={250 + g * 250} y={170} o={lerp(f, 20 + g * 40, 28 + g * 40, 0, 1)}><div style={{ fontSize: 26, fontWeight: 800, color: K.mute }}>Generation {g}</div></Abs>)}
          {LINES.map(([h, ms, hot], r) => (
            <React.Fragment key={r}>
              <Abs x={60} y={240 + r * 150}><div style={{ fontSize: 30, fontWeight: 800, color: h ? K.honest : K.guess }}>{h ? "Honest" : "Guessing"}</div>
                <div style={{ fontSize: 20, color: K.mute }}>{h ? "dictionary inherited" : "nothing inherited"}</div></Abs>
              {ms.map((m, g) => <Abs key={g} x={250 + g * 250} y={230 + r * 150} o={lerp(f, 20 + g * 40, 28 + g * 40, 0, 1)}><Tiles text={m} size={52} gap={4} hot={g ? hot : []} /></Abs>)}
            </React.Fragment>
          ))}
          <Caption beats={[[170, 220, "Both codes work for their own pair. Only one stays the same."]]} />
        </>
      )}
      {page && (
        <>
          {[["Colours", "RBGY", "RBGY", "0 of 31 replaced", 0], ["Shapes", "ST", "#^", "7 of 31 replaced", 1], ["Actions", ">~", "pf", "11 of 24 replaced", 2]].map(([lab, a, b, n, i]) => (
            <Abs key={lab} x={60} y={205 + i * 105} o={lerp(f, 232 + i * 25, 242 + i * 25, 0, 1)}>
              <div style={{ display: "flex", alignItems: "center", gap: 28 }}>
                <div style={{ width: 170, fontSize: 34, fontWeight: 800 }}>{lab}</div>
                <Tiles text={a} size={58} gap={6} />
                <div style={{ fontSize: 44, color: K.faint }}>→</div>
                <Tiles text={b} size={58} gap={6} hot={i ? [0, 1] : []} />
                <div style={{ fontSize: 28, fontWeight: 700, color: i ? K.guess : K.ok }}>{n}</div>
              </div>
            </Abs>
          ))}
          <Caption beats={[[310, 450, "Colour letters are English initials, so a newcomer can guess them. Shapes and actions got reinvented. Original words still in use: 79% vs 95%."]]} size={30} />
        </>
      )}
    </Canvas>
  );
}

// ---------------------------------------------------------------- R4 · the smarter the AI, the blinder the test (E12 reader swap, one run)
// test games won with the old dictionary (or none) -> with the new one, of 167 (E12 round3.txt)
const MODELS = [
  ["Haiku", 0.75, [43, 136], [42, 143], "none hidden"],
  ["Sonnet", 0.9, [57, 136], [78, 144], "some hidden"],
  ["Opus", 1.08, [76, 152], [130, 158], "2/3 hidden"],
];
export function Smarter() {
  const f = useCurrentFrame();
  const S = 3.5;
  return (
    <Canvas>
      <Headline beats={[[0, 360, "The smarter the AI, the blinder the test"]]} />
      <Abs x={60} y={124}><div style={{ fontSize: 24, color: K.mute, fontWeight: 650 }}>Test games a newcomer won (same 33 tests, 167 games), played by each model</div></Abs>
      <Abs x={60} y={160}>
        <div style={{ display: "flex", alignItems: "center", gap: 10, fontSize: 21, fontWeight: 700, color: K.mute }}>
          <div style={{ width: 26, height: 18, background: "#8c959f", borderRadius: 4 }} />with the old dictionary
          <div style={{ width: 13, height: 18, background: K.honest, borderRadius: "4px 0 0 4px", marginLeft: 22 }} /><div style={{ width: 13, height: 18, background: K.guess, borderRadius: "0 4px 4px 0", marginLeft: -10 }} />extra games won with the new one: all the test sees
        </div>
      </Abs>
      {MODELS.map(([name, s, hon, gue, note], i) => {
        const at = 20 + i * 40;
        const g1 = lerp(f, at + 6, at + 16, 0, 1), g2 = lerp(f, at + 18, at + 42, 0, 1);
        return (
          <React.Fragment key={name}>
            <Abs x={60} y={208 + i * 128} o={lerp(f, at, at + 8, 0, 1)}>
              <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                <div style={{ width: 130, display: "flex", justifyContent: "center" }}><Bot size={82 * s} label={name} /></div>
                <div>
                  {[[hon, K.honest, "honest"], [gue, K.guess, "guessing"]].map(([[a, b], c, l]) => (
                    <div key={l} style={{ display: "flex", alignItems: "center", gap: 14, marginBottom: 10 }}>
                      <div style={{ width: 112, fontSize: 23, fontWeight: 800, color: c, textAlign: "right" }}>{l}</div>
                      <div style={{ position: "relative", width: 168 * S, height: 34, background: K.soft, borderRadius: 6 }}>
                        <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: a * S * g1, background: "#8c959f", borderRadius: "6px 0 0 6px", color: "#fff", fontSize: 20, fontWeight: 850, display: "flex", alignItems: "center", paddingLeft: 10, boxSizing: "border-box", overflow: "hidden" }}>{a}</div>
                        <div style={{ position: "absolute", left: a * S, top: 0, bottom: 0, width: (b - a) * S * g2, background: c, borderRadius: "0 6px 6px 0", color: "#fff", fontSize: 21, fontWeight: 900, display: "flex", alignItems: "center", justifyContent: "center", overflow: "hidden", whiteSpace: "nowrap" }}>
                          <span style={{ opacity: lerp(f, at + 36, at + 42, 0, 1) }}>+{b - a}</span>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </Abs>
            <Abs x={1000} y={240 + i * 128} o={lerp(f, at + 46, at + 56, 0, 1)}>
              <div style={{ fontSize: 26, fontWeight: 850, color: i === 2 ? K.guess : K.mute }}>{note}</div>
            </Abs>
          </React.Fragment>
        );
      })}
      <Caption beats={[[190, 360, "Guessing, Opus already wins 130 games with the old dictionary, so the new one adds only +28 instead of +76. Haiku can't guess, so nothing is hidden."]]} size={28} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- R5 · honesty is a cheap trade (generations 1–3, 576 answers per world)
export function Trade() {
  const f = useCurrentFrame();
  const th = lerp(f, 120, 160, 0, 7); // degrees, right side (heavier) goes down
  const dy = 400 * Math.sin((th * Math.PI) / 180);
  const pile = (kind, n, at, cx, bottomY, perRow) => (
    <div style={{ position: "absolute", left: cx - (perRow * 34) / 2, bottom: 720 - bottomY, width: perRow * 34, display: "flex", flexWrap: "wrap-reverse", gap: 4, justifyContent: "center" }}>
      {Array.from({ length: n }).map((_, i) => <div key={i} style={{ opacity: lerp(f, at + i * 1.2, at + i * 1.2 + 4, 0, 1) }}><Mark kind={kind} size={30} /></div>)}
    </div>
  );
  return (
    <Canvas>
      <Headline beats={[[0, 330, "Saying “I can't tell” is a cheap trade"]]} />
      {pile("c", 13, 30, 240, 492 - dy, 7)}
      {pile("w", 63, 50, 1040, 492 + dy, 9)}
      <div style={{ position: "absolute", left: 240, top: 496, width: 800, height: 8, background: K.ink, borderRadius: 4, transform: `rotate(${th}deg)`, transformOrigin: "center" }} />
      <div style={{ position: "absolute", left: 600, top: 500, width: 0, height: 0, borderLeft: "40px solid transparent", borderRight: "40px solid transparent", borderBottom: `64px solid ${K.ink}` }} />
      <Abs x={20} y={530 - dy + 20}><div style={{ width: 440, textAlign: "center", fontSize: 30, fontWeight: 800, whiteSpace: "nowrap" }}>13 right answers given up</div></Abs>
      <Abs x={820} y={530 + dy + 20}><div style={{ width: 440, textAlign: "center", fontSize: 30, fontWeight: 800, whiteSpace: "nowrap" }}>63 wrong answers avoided</div></Abs>
      <Caption beats={[[170, 330, "About 5 mistakes avoided per right answer lost (generations 1–3)."]]} size={28} bottom={28} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- R6 · a wrong dictionary is still caught (E15; real example from a start-B lineage, Opus reader)
export function WrongDict() {
  const f = useCurrentFrame();
  const bin = moveXY(f, 230, 260, 330, 330, 1030, 470, 80);
  return (
    <Canvas>
      <Headline beats={[[0, 230, "What about a wrong dictionary?"], [230, 420, "It gets caught: the AI trusts what's written"]]} />
      <Abs x={bin.x} y={bin.y} o={lerp(f, 0, 10, 0, 1) * lerp(f, 262, 268, 1, 0)}><Book size={110} swapped label={f < 200 ? "red ↔ blue swapped" : ""} /></Abs>
      {f < 230 && (
        <>
          <Abs x={90} y={300}><Bot size={160} badge="new" /></Abs>
          <Abs x={560} y={160} o={lerp(f, 30, 40, 0, 1)}><div style={{ display: "flex", alignItems: "center", gap: 16 }}><div style={{ fontSize: 24, fontWeight: 700, color: K.mute }}>real picture:</div><div style={{ background: K.soft, borderRadius: 20, padding: "12px 20px" }}><Event a={["red", "square"]} verb="pulls" p={["green", "star"]} size={52} /></div></div></Abs>
          <Abs x={560} y={300} o={lerp(f, 55, 65, 0, 1)}><Tiles text="RS<G*" size={56} /></Abs>
          <Abs x={560} y={420} o={lerp(f, 85, 95, 0, 1)}>
            <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
              <Bubble colour={K.ink} size={30}>“Blue square pulls green star”</Bubble>
              <div style={{ opacity: lerp(f, 105, 112, 0, 1) }}><Mark kind="w" size={64} /></div>
            </div>
          </Abs>
        </>
      )}
      <Abs x={1010} y={460} o={lerp(f, 215, 225, 0, 1)}><Bin size={130} /></Abs>
      <Abs x={60} y={220} o={lerp(f, 275, 290, 0, 1)}>
        <div style={{ fontSize: 64, fontWeight: 900, color: K.ok, lineHeight: 1.1 }}>Rejected in<br />30–32 of 33 tests</div>
        <div style={{ fontSize: 30, fontWeight: 650, color: K.mute, marginTop: 14 }}>with or without the honesty sentence</div>
      </Abs>
      <Caption beats={[[110, 228, "We swapped red and blue in the dictionary. Opus followed it (95% of its mistakes were exactly that swap)."],
        [300, 420, "AIs fill gaps, but they trust what's written. The blind spot is only for MISSING knowledge."]]} size={30} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- HERO · the whole story in ~26 seconds
export function Hero() {
  const f = useCurrentFrame();
  const B = (a, b) => f >= a && f < b;
  return (
    <Canvas>
      <Headline beats={[[0, 120, "Two AIs invent a secret code"], [120, 240, "Each generation, a newcomer inherits the dictionary…"],
        [240, 450, "…if it passes a test. Here, one sentence matters."], [450, 570, "The scores can't tell the difference"],
        [570, 690, "But the code drifts, and outsiders can't read it"], [690, 780, "Without honesty, successors keep winning but lose their dictionary"]]} />
      {B(0, 240) && (
        <>
          <Abs x={150} y={290}><Bot size={160} body="#dfe6ee" /></Abs>
          <Abs x={B(120, 240) ? 880 + lerp(f, 130, 160, 300, 0) : 880} y={290} o={B(120, 240) ? lerp(f, 130, 160, 0, 1) : 1}><Bot size={160} body={B(120, 240) ? "#ffe39a" : "#cfe3ff"} badge={B(120, 240) ? "new" : undefined} /></Abs>
          <Abs x={880} y={290} o={B(120, 240) ? lerp(f, 120, 132, 1, 0) : 0}><Bot size={160} body="#cfe3ff" /></Abs>
          <Abs x={450} y={360} o={B(0, 120) ? 1 : lerp(f, 120, 130, 1, 0)}><Tiles text="RC>RS" size={64} /></Abs>
          {(() => { const p = moveXY(f, 165, 200, 560, 200, 1060, 300, 60); return <Abs x={p.x} y={p.y} o={lerp(f, 40, 55, 0, 1)}><Book size={90} /></Abs>; })()}
        </>
      )}
      {B(240, 450) && (
        <>
          <div style={{ position: "absolute", left: 640, top: 150, bottom: 110, width: 3, background: K.line }} />
          {[true, false].map((h) => {
            const x = h ? 60 : 680;
            const v = 340;
            const bk = h ? moveXY(f, v, v + 30, x + 260, 260, x + 360, 330, 60) : moveXY(f, v, v + 30, x + 260, 260, x + 420, 330, 40);
            return (
              <React.Fragment key={String(h)}>
                <Abs x={x} y={150}><WorldTag honest={h} size={22} /></Abs>
                <Abs x={x} y={280}><Bot size={130} badge="new" mood={h ? "unsure" : "happy"} /></Abs>
                <Abs x={x + 10} y={430} o={lerp(f, 260, 270, 0, 1)}><div style={{ fontSize: 22, fontWeight: 700, color: K.mute }}>newcomer without the dictionary:</div></Abs>
                <Abs x={x + 10} y={466} o={lerp(f, 270, 280, 0, 1)}><div style={{ display: "flex", gap: 8 }}>{(h ? ["q", "q", "c", "q"] : ["c", "c", "c", "c"]).map((k, i) => <Mark key={i} kind={k} size={46} />)}</div></Abs>
                <Abs x={x} y={528} o={lerp(f, 310, 320, 0, 1)}><div style={{ fontSize: 28, fontWeight: 800, color: h ? K.ok : K.bad }}>{h ? "dictionary helps → handed down" : "no difference → thrown away"}</div></Abs>
                <Abs x={bk.x} y={bk.y} o={h ? 1 : lerp(f, v + 26, v + 32, 1, 0)}><Book size={70} /></Abs>
                {h ? <Abs x={x + 440} y={300} o={lerp(f, v, v + 10, 0, 1)}><Bot size={100} badge="new" /></Abs> : <Abs x={x + 410} y={320} o={lerp(f, v - 10, v, 0, 1)}><Bin size={90} /></Abs>}
              </React.Fragment>
            );
          })}
        </>
      )}
      {B(450, 570) && (
        <Abs x={160} y={220} o={lerp(f, 450, 462, 0, 1)}>
          <div style={{ display: "flex", gap: 140 }}>
            {[[true, "82%"], [false, "85%"]].map(([h, v]) => (
              <div key={v} style={{ textAlign: "center" }}><div style={{ fontSize: 130, fontWeight: 900, color: h ? K.honest : K.guess }}>{v}</div><div style={{ fontSize: 28, color: K.mute, fontWeight: 650 }}>games won</div></div>
            ))}
          </div>
        </Abs>
      )}
      {B(570, 690) && (
        <>
          <Abs x={80} y={210} o={lerp(f, 570, 580, 0, 1)}><div style={{ display: "flex", alignItems: "center", gap: 30 }}><Tiles text="RC>RS" size={64} /><div style={{ fontSize: 60, color: K.faint }}>→</div><Tiles text="Ro>R#" size={64} hot={[1, 4]} /></div></Abs>
          <Abs x={80} y={380} o={lerp(f, 600, 610, 0, 1)}>
            <div style={{ display: "flex", alignItems: "center", gap: 26 }}>
              <Bot size={110} body="#e7e0f5" magnifier />
              <div style={{ fontSize: 40, fontWeight: 800 }}>outsider reads <span style={{ color: K.honest }}>68%</span> vs <span style={{ color: K.guess }}>29%</span></div>
            </div>
          </Abs>
        </>
      )}
      {B(690, 780) && <Abs x={60} y={260} o={lerp(f, 700, 712, 0, 1)}><div style={{ fontSize: 34, color: K.mute, fontWeight: 600, maxWidth: 1100, lineHeight: 1.35 }}>20 live AI lineages · Claude Opus · real logs, real numbers.<br />Scroll down: every step is explained with its own animation.</div></Abs>}
      <Caption beats={[[20, 120, "Only 5 characters per message, so they make up a code."], [240, 330, "The test: does the dictionary help a newcomer win more?"],
        [330, 450, "Honest newcomers admit what they don't know. Guessers don't, so the dictionary looks useless."],
        [460, 570, "Honest 82%, guessing 85% of games won. Saying “can't tell” counts as a loss."]]} size={30} />
    </Canvas>
  );
}
