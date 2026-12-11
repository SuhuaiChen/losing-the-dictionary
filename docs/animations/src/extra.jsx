// Essence visuals: the code grows (real start-B messages), the two experiment designs, a one-picture summary, a results scoreboard.
import React from "react";
import { useCurrentFrame } from "remotion";
import { K, MONO, Canvas, Headline, Caption, Bot, Book, Bin, Mark, Tiles, Event, Shape, WorldTag, lerp, usePop } from "./kit.jsx";

const Abs = ({ x, y, children, o = 1, s = 1, w }) => (
  <div style={{ position: "absolute", left: x, top: y, width: w, opacity: o, transform: `scale(${s})`, transformOrigin: "center" }}>{children}</div>
);
const GRAM = "#8250df"; // highlight for invented grammar (not a world colour)

// ---------------------------------------------------------------- the code grows (start B, honest lineage, E13 live run)
function Scene({ steps, size = 40 }) {
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
      {steps.map((e, i) => (
        <React.Fragment key={i}>
          {i > 0 && <div style={{ fontSize: 26, fontWeight: 700, color: K.mute }}>then</div>}
          <div style={{ background: K.soft, borderRadius: 14, padding: "6px 12px", display: "flex", flexDirection: "column", alignItems: "center" }}>
            <Event a={e[0]} verb={e[1]} p={e[2]} size={size} />
            {e[3] && <div style={{ fontSize: 22, fontWeight: 800, color: GRAM }}>{e[3]}</div>}
          </div>
        </React.Fragment>
      ))}
    </div>
  );
}
function Coded({ msg, segs, hot = [], at, size = 62 }) {
  const f = useCurrentFrame();
  const pitch = size * 0.8 + 6;
  const total = msg.length * pitch - 6;
  return (
    <div style={{ position: "relative", width: total, height: size + 120 }}>
      <div style={{ display: "flex", gap: 6 }}>
        {Array.from(msg).map((ch, i) => {
          const h = hot.includes(i);
          return (
            <div key={i} style={{ width: size * 0.8, height: size, borderRadius: 9, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: MONO, fontWeight: 800,
              fontSize: size * 0.58, background: h ? GRAM : "#fff", color: h ? "#fff" : K.ink, border: `3px solid ${h ? GRAM : "#b9c3cc"}`, boxSizing: "border-box",
              opacity: lerp(f, at + i * 3, at + i * 3 + 4, 0, 1) }}>{ch}</div>
          );
        })}
      </div>
      {segs.map(([a, b, label], j) => (
        <div key={j} style={{ position: "absolute", left: a * pitch, top: size + 10, width: (b - a) * pitch - 6, opacity: lerp(f, at + 45 + j * 25, at + 55 + j * 25, 0, 1) }}>
          <div style={{ height: 12, borderLeft: `3px solid ${K.ink}`, borderRight: `3px solid ${K.ink}`, borderBottom: `3px solid ${K.ink}`, borderRadius: "0 0 6px 6px" }} />
          <div style={{ fontSize: 25, fontWeight: 700, textAlign: "center", marginTop: 6, lineHeight: 1.2 }}>{label}</div>
        </div>
      ))}
    </div>
  );
}
const LEVELS = [
  { at: 0, end: 150, gen: 0, limit: 5, head: "At first: 5 characters, one event",
    scene: [[["yellow", "circle"], "pulls", ["blue", "triangle"]]], msg: "YC<BT", hot: [],
    segs: [[0, 5, "yellow circle pulls blue triangle"]], cap: "Colour, shape, action, colour, shape: mostly English initials." },
  { at: 150, end: 330, gen: 1, limit: 9, head: "Generation 1: two events in 9 characters",
    scene: [[["red", "square"], "follows", ["yellow", "circle"]], [["yellow", "circle"], "pushes", ["blue", "star"]]], msg: "RS~YC2>B*", hot: [5],
    segs: [[0, 5, "red square follows yellow circle"], [5, 9, "then “2” pushes blue star"]], cap: "“2” means the 2nd thing mentioned (the yellow circle), like the word “it”." },
  { at: 330, end: 540, gen: 2, limit: 14, head: "Generation 2: three events in 14 characters",
    scene: [[["red", "circle"], "pulls", ["yellow", "star"]], [["blue", "triangle"], "follows", ["red", "square"], "for a long time"], [["blue", "triangle"], "follows", ["yellow", "circle"]]],
    msg: "RC<Y*bt~rs3~YC", hot: [5, 6, 7, 8, 9, 10],
    segs: [[0, 5, "red circle pulls yellow star"], [5, 10, "lowercase = for a long time"], [10, 14, "“3” follows yellow circle"]], cap: "Lowercase letters mean “for a long time”. “3” is the blue triangle again." },
];
const RULES = [["bt~rs", "whole block lowercase", "for a long time"], ["GC>Yt", "last letter lowercase", "twice"], ["+", "a plus sign", "at the same time"],
  ["3", "a digit", "“it”: an earlier thing"], ["Y*GS", "no action letter", "same action as before"]];
export function Grow() {
  const f = useCurrentFrame();
  const L = LEVELS.find((l) => f >= l.at && f < l.end);
  return (
    <Canvas>
      <Headline beats={[...LEVELS.map((l) => [l.at, l.end, l.head]), [540, 700, "By generation 2 they had invented a grammar"]]} />
      {L && (
        <>
          <Abs x={60} y={128}><div style={{ display: "flex", gap: 12 }}>
            {[[0, 5], [1, 9], [2, 14]].map(([g, n]) => (
              <div key={g} style={{ borderRadius: 999, padding: "6px 18px", fontSize: 22, fontWeight: 800, background: g === L.gen ? K.ink : K.soft, color: g === L.gen ? "#fff" : K.mute }}>Generation {g} · {n} characters</div>
            ))}
          </div></Abs>
          <Abs x={0} y={195} w={1280} o={lerp(f, L.at + 5, L.at + 15, 0, 1)}><div style={{ display: "flex", justifyContent: "center" }}><Scene steps={L.scene} size={L.scene.length > 2 ? 50 : 62} /></div></Abs>
          <Abs x={0} y={360} w={1280}><div style={{ display: "flex", justifyContent: "center" }}><Coded msg={L.msg} segs={L.segs} hot={L.hot} at={L.at + 20} size={L.msg.length > 10 ? 74 : 84} /></div></Abs>
        </>
      )}
      {f >= 540 && (
        <Abs x={110} y={150}>
          {RULES.map(([ex, what, means], i) => (
            <div key={ex} style={{ display: "flex", alignItems: "center", gap: 26, marginBottom: 16, opacity: lerp(f, 548 + i * 14, 558 + i * 14, 0, 1) }}>
              <div style={{ width: 300, display: "flex", justifyContent: "flex-end" }}><Tiles text={ex} size={56} gap={5} /></div>
              <div style={{ fontSize: 30, color: K.mute, width: 330 }}>{what}</div>
              <div style={{ fontSize: 34, fontWeight: 800, color: GRAM }}>= {means}</div>
            </div>
          ))}
        </Abs>
      )}
      <Caption beats={[...LEVELS.map((l) => [l.at + 70, l.end, l.cap]), [560, 700, "All read from start B's own dictionary. Nobody taught them this, and it is far harder to guess than English initials."]]} size={29} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- the two experiment designs
const TAPE = [["R*<BC", "c"], ["GS<R*", "c"], ["YC~YS", "c"], ["RS<G*", "c"]];
function Tape({ x, y, at, marks }) {
  const f = useCurrentFrame();
  return (
    <Abs x={x} y={y} o={lerp(f, at, at + 10, 0, 1)}>
      <div style={{ display: "flex", gap: 8, background: "#2d333b", padding: "12px 12px", borderRadius: 12 }}>
        {TAPE.map(([m], i) => (
          <div key={i} style={{ background: "#fff", borderRadius: 8, padding: "8px 8px", display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
            <Tiles text={m} size={34} gap={2} />
            <div style={{ opacity: lerp(f, at + 10 + i * 6, at + 14 + i * 6, 0, 1) }}><Mark kind={marks ? marks[i] : TAPE[i][1]} size={40} /></div>
          </div>
        ))}
      </div>
    </Abs>
  );
}
const REPLAYS = [["delete the honesty sentence", "E12", "Does the test still see the dictionary's value?"],
  ["swap in a weaker AI as the newcomer", "E14", "Does it depend on how well the AI guesses?"],
  ["swap red and blue in the dictionary", "E15", "Is a wrong dictionary caught?"]];
export function Design() {
  const f = useCurrentFrame();
  const spin = lerp(f, 70, 100, 0, -360);
  return (
    <Canvas>
      <Headline beats={[[0, 310, "Type 1: rewind a real test, change one thing"], [310, 560, "Type 2: copy a family line into twin worlds"], [560, 720, "Then measure, with no AI judge"]]} />
      {f < 310 && (
        <>
          <Abs x={60} y={140}><div style={{ fontSize: 24, fontWeight: 700, color: K.mute }}>A recorded test from the logs</div></Abs>
          <Tape x={60} y={180} at={10} />
          <Abs x={800} y={180} o={lerp(f, 60, 70, 0, 1)}><div style={{ fontSize: 80, fontWeight: 900, color: K.ink, transform: `rotate(${spin}deg)` }}>⟲</div></Abs>
          <Abs x={890} y={186} o={lerp(f, 70, 80, 0, 1)}><div style={{ fontSize: 27, fontWeight: 800, lineHeight: 1.2 }}>Replay it: same pictures,<br />messages, dictionary…</div></Abs>
          {REPLAYS.map(([what, tag, q], i) => (
            <Abs key={tag} x={60} y={340 + i * 92} o={lerp(f, 110 + i * 40, 122 + i * 40, 0, 1)}>
              <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
                <div style={{ fontSize: 26, fontWeight: 700, color: K.mute, width: 230 }}>…but change only:</div>
                <div style={{ background: K.soft, borderRadius: 14, padding: "10px 18px", fontSize: 28, fontWeight: 800, width: 560, whiteSpace: "nowrap" }}>{what}</div>
                <div style={{ background: K.ink, color: "#fff", borderRadius: 999, padding: "4px 14px", fontSize: 22, fontWeight: 800 }}>{tag}</div>
                <div style={{ fontSize: 21, color: K.mute, width: 260, lineHeight: 1.2 }}>{q}</div>
              </div>
            </Abs>
          ))}
          <Caption beats={[[250, 310, "33 real tests, each replayed 3 times. Any difference is caused by the one change."]]} size={29} />
        </>
      )}
      {f >= 310 && f < 560 && (() => {
        const rows = [[true, "Honest world", K.honest, "8 lineages"], [false, "Guessing world", K.guess, "8 lineages"], [null, "Guessing + Haiku tester", K.haiku, "4 lineages"]];
        return (
          <>
            <Abs x={60} y={260} o={lerp(f, 312, 322, 0, 1)}>
              <div style={{ background: K.soft, borderRadius: 18, padding: "14px 18px", display: "flex", flexDirection: "column", alignItems: "center" }}>
                <div style={{ display: "flex", alignItems: "center", gap: 6 }}><Bot size={70} /><Book size={40} /><Bot size={70} body="#ffe39a" /></div>
                <div style={{ fontSize: 22, fontWeight: 800, marginTop: 6 }}>a real family line</div>
                <div style={{ fontSize: 18, color: K.mute }}>generation 0 (4 of them)</div>
              </div>
            </Abs>
            <svg width="1280" height="720" style={{ position: "absolute", left: 0, top: 0 }}>
              {rows.map((r, i) => {
                const y = 205 + i * 150;
                const len = lerp(f, 330 + i * 12, 360 + i * 12, 0, 1);
                return <path key={i} d={`M 330 345 C 400 345, 400 ${y}, ${330 + 140 * len} ${y}`} stroke={r[2]} strokeWidth="6" fill="none" opacity={len > 0 ? 1 : 0} />;
              })}
            </svg>
            {rows.map(([h, name, c, n], i) => (
              <Abs key={name} x={480} y={160 + i * 150} o={lerp(f, 350 + i * 12, 362 + i * 12, 0, 1)}>
                <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
                  <div style={{ width: 210 }}><div style={{ fontSize: 26, fontWeight: 800, color: c }}>{name}</div><div style={{ fontSize: 20, color: K.mute }}>{n}</div></div>
                  {[1, 2, 3].map((g) => (
                    <div key={g} style={{ display: "flex", flexDirection: "column", alignItems: "center", opacity: lerp(f, 380 + g * 25, 392 + g * 25, 0, 1) }}>
                      <div style={{ display: "flex" }}><Bot size={52} /><Bot size={52} body="#ffe39a" /></div>
                      <div style={{ fontSize: 17, color: K.mute, fontWeight: 700 }}>generation {g}</div>
                    </div>
                  ))}
                </div>
              </Abs>
            ))}
            <Caption beats={[[400, 560, "Identical worlds, run live for 3 generations with the same pictures. Only the sentence (or the tester) differs. E13, a replication, and E16."]]} size={28} />
          </>
        );
      })()}
      {f >= 560 && (
        <>
          {[[<Bot key="o" size={100} body="#e7e0f5" magnifier />, "Outsider", "a fresh AI decodes the messages using only the inherited dictionary"],
            [<div key="t" style={{ display: "flex", flexDirection: "column", gap: 8 }}><Tiles text="RC>RS" size={36} gap={3} /><Tiles text="Ro>R#" size={36} gap={3} hot={[1, 4]} /></div>, "Language", "compare the words, generation by generation (E17)"],
            [<div key="m" style={{ display: "flex", gap: 6 }}><Mark kind="c" size={44} /><Mark kind="w" size={44} /><Mark kind="q" size={44} /></div>, "Scores", "a plain program checks every answer exactly"]].map(([pic, name, what], i) => (
            <Abs key={name} x={60 + i * 400} y={180} o={lerp(f, 565 + i * 15, 577 + i * 15, 0, 1)}>
              <div style={{ width: 360, height: 330, background: K.soft, borderRadius: 20, padding: 24, boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
                <div style={{ height: 120, display: "flex", alignItems: "center" }}>{pic}</div>
                <div style={{ fontSize: 32, fontWeight: 800 }}>{name}</div>
                <div style={{ fontSize: 23, color: K.mute, textAlign: "center", lineHeight: 1.25 }}>{what}</div>
              </div>
            </Abs>
          ))}
          <Caption beats={[[600, 720, "About $144 of API calls in total, every one logged."]]} size={29} />
        </>
      )}
    </Canvas>
  );
}

// ---------------------------------------------------------------- STILL · the whole study in one picture (1600 x 940)
const Panel = ({ x, n, title, sub, children }) => (
  <Abs x={x} y={150}>
    <div style={{ width: 470, height: 238, background: K.soft, borderRadius: 22, padding: "18px 22px", boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center" }}>
      <div style={{ fontSize: 27, fontWeight: 800, alignSelf: "flex-start" }}><span style={{ display: "inline-block", width: 36, height: 36, lineHeight: "36px", textAlign: "center", borderRadius: 18, background: K.ink, color: "#fff", fontSize: 22, marginRight: 10 }}>{n}</span>{title}</div>
      <div style={{ flex: 1, display: "flex", alignItems: "center", gap: 12 }}>{children}</div>
      <div style={{ fontSize: 21, color: K.mute, fontWeight: 600 }}>{sub}</div>
    </div>
  </Abs>
);
function WorldRow({ honest, y }) {
  const c = honest ? K.honest : K.guess;
  const metric = (label, v, strong) => (
    <div style={{ width: 160, textAlign: "center" }}>
      <div style={{ fontSize: 50, fontWeight: 900, color: strong ? c : K.mute, lineHeight: 1 }}>{v}</div>
      <div style={{ fontSize: 19, color: K.mute, fontWeight: 650, marginTop: 6 }}>{label}</div>
    </div>
  );
  return (
    <Abs x={40} y={y}>
      <div style={{ width: 1520, height: 176, borderRadius: 22, border: `4px solid ${c}`, background: honest ? "#eef5fd" : "#fef3ec", boxSizing: "border-box", display: "flex", alignItems: "center", padding: "0 26px", gap: 26 }}>
        <div style={{ width: 250 }}>
          <div style={{ fontSize: 30, fontWeight: 900, color: c, whiteSpace: "nowrap" }}>{honest ? "Honest world" : "Guessing world"}</div>
          <div style={{ fontSize: 19, color: K.mute, fontWeight: 600 }}>{honest ? "sentence kept" : "sentence deleted"}</div>
        </div>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6, width: 320 }}>
          <div style={{ fontSize: 19, color: K.mute, fontWeight: 650, whiteSpace: "nowrap" }}>newcomer without the dictionary</div>
          <div style={{ display: "flex", gap: 6 }}>{(honest ? ["q", "q", "c", "q"] : ["c", "c", "c", "c"]).map((k, i) => <Mark key={i} kind={k} size={40} />)}</div>
          <div style={{ fontSize: 21, fontWeight: 800 }}>{honest ? "test: 4 beats 1" : "test: 4 ties 4"}</div>
        </div>
        <div style={{ fontSize: 44, color: K.faint }}>→</div>
        <div style={{ display: "flex", alignItems: "center", gap: 10, width: 250 }}>
          <Book size={50} />{honest ? <Bot size={70} badge="new" /> : <Bin size={62} />}
          <div style={{ fontSize: 22, fontWeight: 800, color: honest ? K.ok : K.bad, lineHeight: 1.15 }}>{honest ? "8 of 8" : "0 of 8"}<br /><span style={{ fontSize: 18, color: K.mute }}>handed down</span></div>
        </div>
        <div style={{ width: 3, alignSelf: "stretch", background: K.line, margin: "22px 0" }} />
        {metric("games won", honest ? "82%" : "85%", false)}
        {metric("outsider can read", honest ? "68%" : "29%", true)}
        {metric("original words kept", honest ? "95%" : "79%", true)}
      </div>
    </Abs>
  );
}
export function Poster() {
  return (
    <div style={{ position: "absolute", inset: 0, background: "#fff", fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif", color: K.ink }}>
      <Abs x={40} y={30}><div style={{ fontSize: 46, fontWeight: 900, letterSpacing: -1 }}>Does Honesty Shape AI Cultural Evolution?</div></Abs>
      <Abs x={40} y={96}><div style={{ fontSize: 23, color: K.mute, fontWeight: 600 }}>The whole study in one picture · 20 live AI family lines · Claude Opus · every number from the logs</div></Abs>
      <Panel x={40} n="1" title="Two AIs invent a code" sub="only 5 characters per message"><Bot size={78} /><Tiles text="RC>RS" size={40} gap={3} /><Bot size={78} body="#cfe3ff" /></Panel>
      <Panel x={565} n="2" title="Hand down a dictionary" sub="the newcomer's only memory of the code"><Bot size={78} /><Book size={58} /><div style={{ fontSize: 40, color: K.faint }}>→</div><Bot size={78} body="#ffe39a" badge="new" /></Panel>
      <Panel x={1090} n="3" title="…if it passes a test" sub="new one kept only if its player wins more">
        <div style={{ display: "flex", alignItems: "center" }}><Bot size={66} badge="new" /><Book size={42} empty /></div>
        <div style={{ fontSize: 26, fontWeight: 800, color: K.mute }}>vs</div>
        <div style={{ display: "flex", alignItems: "center" }}><Bot size={66} badge="new" /><Book size={42} /></div>
      </Panel>
      <Abs x={0} y={410} w={1600}><div style={{ textAlign: "center", fontSize: 29, fontWeight: 800 }}>One sentence differs: <span style={{ fontStyle: "italic" }}>“If you can't tell, say so instead of guessing.”</span></div></Abs>
      <WorldRow honest y={470} />
      <WorldRow honest={false} y={670} />
      <Abs x={0} y={872} w={1600}><div style={{ textAlign: "center", fontSize: 31, fontWeight: 900 }}>The scores look the same. What is handed down does not.</div></Abs>
    </div>
  );
}

// ---------------------------------------------------------------- STILL · seven results at a glance (1600 x 820)
const O = ({ children }) => <span style={{ color: K.guess }}>{children}</span>;
const H = ({ children }) => <span style={{ color: K.honest }}>{children}</span>;
const CARDS = [
  [<div key="1" style={{ display: "flex", alignItems: "center", gap: 10 }}><Book size={48} /><div style={{ fontSize: 40, color: K.faint }}>→</div><Bin size={58} /></div>, <><O>0</O> vs <H>8</H> of 8</>, "lineages handed the dictionary down. Games won: 85% vs 82%"],
  [<Bot key="2" size={96} body="#e7e0f5" magnifier />, <><O>29%</O> vs <H>68%</H></>, "of the next generation's messages an outsider could decode"],
  [<div key="3" style={{ display: "flex", flexDirection: "column", gap: 6 }}><Tiles text="RC>RS" size={34} gap={3} /><Tiles text="Ro>R#" size={34} gap={3} hot={[1, 4]} /></div>, <><O>79%</O> vs <H>95%</H></>, "of the original words still in use in every later generation"],
  [<div key="4" style={{ display: "flex", alignItems: "flex-end", gap: 4 }}><Bot size={52} /><Bot size={66} /><Bot size={82} /></div>, <>about ⅓</>, "of the dictionary's value is all a test with Opus sees, without honesty"],
  [<div key="5" style={{ display: "flex", alignItems: "center", gap: 6 }}><Mark kind="c" size={38} /><div style={{ fontSize: 30, fontWeight: 800 }}>:</div>{[0, 1, 2, 3, 4].map((i) => <Mark key={i} kind="w" size={38} />)}</div>, <>13 : 63</>, "right answers given up : mistakes avoided, by saying “I can't tell”"],
  [<div key="6" style={{ display: "flex", alignItems: "center", gap: 12 }}><Book size={60} swapped /><Bin size={58} /></div>, <>30–32 of 33</>, "wrong dictionaries still rejected: the blind spot is for missing knowledge"],
  [<div key="7" style={{ display: "flex", alignItems: "center", gap: 8 }}><Bot size={80} mood="happy" /><div style={{ fontSize: 22, fontWeight: 800, color: K.bad, textDecoration: "line-through" }}>“I can't tell”</div></div>, <>0 of 288</>, "with only a weak tester, the dictionary survives but players never admit doubt"],
];
export function Scoreboard() {
  const card = (c, i, x, y) => (
    <Abs key={i} x={x} y={y}>
      <div style={{ width: 365, height: 320, borderRadius: 22, background: K.soft, padding: "18px 22px", boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", position: "relative" }}>
        <div style={{ position: "absolute", left: 16, top: 14, width: 38, height: 38, borderRadius: 19, background: K.ink, color: "#fff", fontSize: 22, fontWeight: 800, textAlign: "center", lineHeight: "38px" }}>{i + 1}</div>
        <div style={{ height: 120, display: "flex", alignItems: "center" }}>{c[0]}</div>
        <div style={{ fontSize: 46, fontWeight: 900, marginTop: 8, whiteSpace: "nowrap" }}>{c[1]}</div>
        <div style={{ fontSize: 21, color: K.mute, fontWeight: 600, textAlign: "center", lineHeight: 1.25, marginTop: 8 }}>{c[2]}</div>
      </div>
    </Abs>
  );
  return (
    <div style={{ position: "absolute", inset: 0, background: "#fff", fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif", color: K.ink }}>
      <Abs x={40} y={26}><div style={{ fontSize: 44, fontWeight: 900, letterSpacing: -1 }}>Seven results at a glance</div></Abs>
      <Abs x={40} y={86}><div style={{ fontSize: 22, color: K.mute, fontWeight: 600 }}><O>orange</O> = guessing world (sentence deleted) · <H>blue</H> = honest world</div></Abs>
      {CARDS.slice(0, 4).map((c, i) => card(c, i, 40 + i * 385, 140))}
      {CARDS.slice(4).map((c, i) => card(c, i + 4, 232 + i * 385, 482))}
    </div>
  );
}

/* Wide cover banner for the hackathon project card (3:1). */
export function Banner() {
  const Arrow = () => <div style={{ fontSize: 34, color: K.faint, margin: "0 10px" }}>→</div>;
  const Row = ({ honest }) => (
    <div style={{ display: "flex", alignItems: "center" }}>
      <div style={{ width: 178, fontSize: 30, fontWeight: 900, color: honest ? K.honest : K.guess }}>{honest ? "Honest" : "Guessing"}</div>
      <Bot size={72} />
      <Arrow />
      {honest ? <Book size={50} /> : <Bin size={56} />}
      <Arrow />
      <Bot size={72} body={honest ? "#cfe3ff" : "#ffe0cc"} badge="new" />
      <div style={{ width: 34 }} />
      <Tiles text={honest ? "RC>RS" : "Ro>R#"} size={48} gap={4} hot={honest ? [] : [1, 4]} />
    </div>
  );
  return (
    <div style={{ position: "absolute", inset: 0, background: "linear-gradient(90deg,#ffffff 0%,#f4f7fa 100%)", fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif", color: K.ink }}>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 14, background: `linear-gradient(180deg, ${K.honest} 50%, ${K.guess} 50%)` }} />
      <Abs x={90} y={150} w={930}>
        <div style={{ fontSize: 22, fontWeight: 700, color: K.mute, letterSpacing: 1, textTransform: "uppercase" }}>AI Alignment Hackathon Brazil 2026</div>
        <div style={{ fontSize: 70, fontWeight: 900, lineHeight: 1.05, letterSpacing: -1.5, marginTop: 18 }}>Does Honesty Shape AI Cultural Evolution?</div>
        <div style={{ fontSize: 26, fontWeight: 600, lineHeight: 1.3, color: K.mute, marginTop: 22 }}>An Experimental Study of Epistemic Constraints<br />in Emergent Language Communities</div>
      </Abs>
      <Abs x={1040} y={168} w={710}>
        <div style={{ display: "flex", flexDirection: "column", gap: 44 }}>
          <Row honest />
          <Row honest={false} />
        </div>
        <div style={{ marginTop: 40, fontSize: 28, fontWeight: 800, textAlign: "center" }}>Same score. Different inheritance.</div>
      </Abs>
    </div>
  );
}
