// Setup clips: why it matters, the game, the relay, the one sentence, the quiz (gatekeeper test).
import React from "react";
import { useCurrentFrame } from "remotion";
import { K, Canvas, Headline, Caption, Bot, Book, Bin, Mark, Tiles, Event, Bubble, WorldTag, lerp, inOut, moveXY, usePop, MONO } from "./kit.jsx";

const Abs = ({ x, y, children, o = 1, s = 1 }) => (
  <div style={{ position: "absolute", left: x, top: y, opacity: o, transform: `scale(${s})`, transformOrigin: "center" }}>{children}</div>
);
const Pill = ({ children, bg = K.ink, size = 28 }) => (
  <span style={{ background: bg, color: "#fff", borderRadius: 999, padding: "6px 18px", fontSize: size, fontWeight: 800, whiteSpace: "nowrap" }}>{children}</span>
);

// ---------------------------------------------------------------- 1 · why it matters
export function Loop() {
  const f = useCurrentFrame();
  const drop = moveXY(f, 110, 150, 300, 300, 560, 520, 60);
  const v2 = usePop(40);
  return (
    <Canvas>
      <Headline beats={[[0, 230, "Self-improving AI keeps whatever scores higher"], [230, 330, "Does this really happen? We tested it."]]} />
      <Abs x={110} y={250} o={lerp(f, 100, 140, 1, 0.25)}><Bot size={170} label="Version 1" /></Abs>
      <Abs x={140} y={180} o={lerp(f, 0, 10, 0, 1)}><Pill bg={K.mute}>score 82</Pill></Abs>
      <Abs x={870} y={250} s={v2}><Bot size={170} body="#cfe3ff" label="Version 2" /></Abs>
      <Abs x={900} y={180} o={lerp(f, 40, 50, 0, 1)}><Pill bg={K.ok}>score 85 ✓ keep</Pill></Abs>
      <Abs x={470} y={300} o={lerp(f, 50, 60, 0, 1) * lerp(f, 140, 150, 1, 0)}><div style={{ fontSize: 90, color: K.faint }}>→</div></Abs>
      {/* its notes / documentation */}
      <Abs x={drop.x} y={drop.y}><Book size={74} label={f < 110 ? "its notes" : ""} /></Abs>
      <Abs x={540} y={520} o={lerp(f, 100, 112, 0, 1)}><Bin size={110} /></Abs>
      <Caption beats={[[40, 110, "A new version scores higher, so it replaces the old one…"], [150, 330, "…but the old version's notes were left behind. The score never saw them."]]} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- 2 · the game
const KEY = [["R", "red"], ["C", "circle"], [">", "pushes"], ["R", "red"], ["S", "square"]];
export function Game2() {
  const f = useCurrentFrame();
  const typed = Math.floor(lerp(f, 40, 100, 0, 5.99));
  const fly = lerp(f, 110, 135, 0, 1);
  const rebuilt = usePop(150);
  const book = usePop(232);
  return (
    <Canvas>
      <Headline beats={[[0, 230, "Two AIs invent a secret code"], [230, 360, "…and write it down in a dictionary"]]} />
      {/* sender + scene */}
      <Abs x={70} y={170} o={lerp(f, 220, 232, 1, 0)}>
        <div style={{ background: K.soft, borderRadius: 24, padding: "20px 26px" }}><Event a={["red", "circle"]} verb="pushes" p={["red", "square"]} size={64} /></div>
      </Abs>
      <Abs x={120} y={330} o={lerp(f, 220, 232, 1, 0)}><Bot size={150} label="Sender sees it" /></Abs>
      {/* message */}
      <Abs x={445 + fly * 40} y={380} o={lerp(f, 220, 232, 1, 0)}>
        <Tiles text={"RC>RS".slice(0, typed)} size={74} />
        <div style={{ display: "flex", gap: 6, marginTop: 6 }}>
          {KEY.slice(0, typed).map(([, w], i) => <div key={i} style={{ width: 59, textAlign: "center", fontSize: 17, color: K.mute, fontWeight: 600 }}>{w}</div>)}
        </div>
      </Abs>
      {/* receiver rebuilds */}
      <Abs x={950} y={330} o={lerp(f, 220, 232, 1, 0)}><Bot size={150} label="Receiver rebuilds it" /></Abs>
      <Abs x={880} y={170} o={rebuilt * lerp(f, 220, 232, 1, 0)} s={rebuilt}>
        <div style={{ background: "#eaf6ee", borderRadius: 24, padding: "20px 26px", display: "flex", alignItems: "center", gap: 18 }}>
          <Event a={["red", "circle"]} verb="pushes" p={["red", "square"]} size={64} />
          <Mark kind="c" size={60} />
        </div>
      </Abs>
      {/* the dictionary */}
      <Abs x={260} y={200} o={book} s={0.7 + book * 0.3}><Book size={170} /></Abs>
      <Abs x={520} y={210} o={book}>
        {[["R", "red"], ["C", "circle"], [">", "pushes"], ["S", "square"], ["…", "and so on"]].map(([k, v], i) => (
          <div key={k} style={{ display: "flex", alignItems: "center", gap: 18, marginBottom: 12, opacity: lerp(f, 245 + i * 10, 255 + i * 10, 0, 1) }}>
            <div style={{ width: 62, fontFamily: MONO, fontWeight: 800, fontSize: 44, textAlign: "center", border: `3px solid #b9c3cc`, borderRadius: 10 }}>{k}</div>
            <div style={{ fontSize: 36, fontWeight: 650 }}>= {v}</div>
          </div>
        ))}
      </Abs>
      <Caption beats={[[20, 140, "Only 5 characters allowed. A full sentence won't fit."], [150, 228, "A program checks the answer. No AI judge."],
        [300, 360, "Each generation writes this dictionary for whoever comes next."]]} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- 3 · the relay
const BODIES = ["#dfe6ee", "#ffe39a", "#cfe3ff", "#ffd2c4", "#d6f0cc"];
export function Relay() {
  const f = useCurrentFrame();
  const T0 = 40, P = 125; // each hand-off cycle
  const k = Math.max(0, Math.min(2, Math.floor((f - T0) / P)));
  const t = f - T0 - k * P; // frame within the cycle
  // seats: who sits left/right after each hand-off (who leaves alternates)
  const seats = [[0, 1], [2, 1], [2, 3], [4, 3]];
  const leaveSide = [0, 1, 0];
  const before = seats[k], after = seats[k + 1], side = leaveSide[k];
  const active = f >= T0;
  const leaving = active ? lerp(t, 70, 92, 0, 1) : 0;
  const arriving = active ? lerp(t, 92, 115, 0, 1) : 0;
  const gen = !active ? 0 : t >= 92 ? k + 1 : k;
  const xs = [300, 760];
  const bookPos = active ? moveXY(t, 92, 115, 560, 220, side === 0 ? 170 : 960, 470, 90) : { x: 560, y: 220 };
  const bookBack = active ? lerp(t, 118, 124, 0, 1) : 0;
  const bx = bookPos.x + (560 - bookPos.x) * bookBack, by = bookPos.y + (220 - bookPos.y) * bookBack;
  const written = active ? lerp(t, 20, 50, 0, 1) : 0;
  return (
    <Canvas>
      <Headline beats={[[0, 470, "Each generation hands down its dictionary"]]} />
      <Abs x={60} y={130}>
        <div style={{ display: "flex", gap: 14 }}>
          {[0, 1, 2, 3].map((g) => (
            <div key={g} style={{ borderRadius: 14, padding: "8px 18px", background: g === gen ? K.ink : K.soft, color: g === gen ? "#fff" : K.mute }}>
              <div style={{ fontSize: 24, fontWeight: 800 }}>Generation {g}</div>
            </div>
          ))}
        </div>
      </Abs>
      {[0, 1].map((s) => {
        const who = s === side && gen > k ? after[s] : before[s];
        const isLeaving = s === side && t < 92 && leaving > 0;
        const isNew = s === side && gen > k;
        const x = xs[s] + (isLeaving ? (s === 0 ? -1 : 1) * leaving * 260 : 0) + (isNew ? (s === 0 ? -1 : 1) * (1 - arriving) * 260 : 0);
        const o = isLeaving ? 1 - leaving : isNew ? arriving : 1;
        const fresh = (gen > 0 && ((s === 0 && [1, 3].includes(gen)) || (s === 1 && gen === 2))) && (isNew || t < 70);
        return <Abs key={s} x={x} y={360} o={o}><Bot size={170} body={BODIES[who]} badge={fresh ? "new" : undefined} label={fresh ? "newcomer" : "player"} /></Abs>;
      })}
      {/* playing: a message bouncing */}
      {active && t < 20 && <Abs x={470 + Math.sin((t / 20) * Math.PI) * 120} y={420}><Tiles text="RC>RS" size={34} gap={3} /></Abs>}
      <Abs x={bx} y={by}><Book size={88 + written * 8} label={active && t >= 20 && t < 60 ? "updated" : ""} /></Abs>
      <Abs x={680} y={250} o={active ? inOut(t, 55, 92, 6) : 0}><Pill bg={K.ok} size={24}>passes the test ✓</Pill></Abs>
      <Caption beats={[[0, 40, "Two players share a code and a dictionary."], [40, 300, "Play → update the dictionary → one player leaves → a newcomer gets the dictionary."],
        [300, 470, "The newcomer starts with nothing else. The dictionary is its whole memory of the code."]]} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- 4 · the one sentence
function Half({ honest, msg, answer, mark, at }) {
  const f = useCurrentFrame();
  const x = honest ? 60 : 680;
  return (
    <>
      <Abs x={x} y={228}><WorldTag honest={honest} size={24} /></Abs>
      <Abs x={x + 10} y={290}><Tiles text={msg} size={msg.length > 6 ? 44 : 56} gap={4} /></Abs>
      <Abs x={x} y={390}><Bot size={130} mood={mark === "q" ? "unsure" : "happy"} /></Abs>
      <Abs x={x + 160} y={392} o={lerp(f, at, at + 10, 0, 1)}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Bubble colour={honest ? K.honest : K.guess} size={27} style={{ maxWidth: 300 }}>{answer}</Bubble>
          <div style={{ opacity: lerp(f, at + 18, at + 24, 0, 1) }}><Mark kind={mark} size={58} /></div>
        </div>
      </Abs>
    </>
  );
}
function RealScene({ events }) {
  return (
    <Abs x={0} y={128}>
      <div style={{ width: 1280, display: "flex", justifyContent: "center", alignItems: "center", gap: 22 }}>
        <div style={{ fontSize: 24, fontWeight: 700, color: K.mute }}>The real picture:</div>
        {events.map((e, i) => (
          <React.Fragment key={i}>
            {i > 0 && <div style={{ fontSize: 24, fontWeight: 700, color: K.mute }}>then</div>}
            <div style={{ background: K.soft, borderRadius: 16, padding: "6px 14px" }}><Event a={e[0]} verb={e[1]} p={e[2]} size={40} /></div>
          </React.Fragment>
        ))}
      </div>
    </Abs>
  );
}
export function Sentence() {
  const f = useCurrentFrame();
  const one = f < 230;
  return (
    <Canvas>
      <Headline beats={[[0, 230, "Most messages: the guesser looks smarter"], [230, 460, "But a guess hides what it doesn't know"]]} />
      <div style={{ position: "absolute", left: 650, top: 225, bottom: 120, width: 3, background: K.line }} />
      {one ? (
        <>
          <RealScene events={[[["green", "square"], "pulls", ["red", "star"]]]} />
          <Half honest msg="GS<R*" answer="I can't tell." mark="q" at={50} />
          <Half msg="GS<R*" answer="Green square pulls red star!" mark="c" at={50} />
        </>
      ) : (
        <>
          <RealScene events={[[["red", "triangle"], "follows", ["green", "circle"]], [["red", "square"], "pulls", ["yellow", "star"]]]} />
          <Half honest msg="RT~GCS<Y*" answer="I can't tell." mark="q" at={270} />
          <Half msg="R^~Go#<Y*" answer="Green square pulls yellow star!" mark="w" at={270} />
        </>
      )}
      <Caption beats={[[20, 225, "A newcomer with no dictionary. The guesser is right: G, S, R are English initials."],
        [240, 460, "Both senders left out the square's colour. The guesser filled in “green”. It was red."]]} />
    </Canvas>
  );
}

// ---------------------------------------------------------------- 5 · the quiz (gatekeeper test), real data: start B, first hand-off
const ROUNDS = [
  { honest: true, old: ["q", "q", "c", "q"], neu: ["c", "c", "c", "c"], verdict: "4 beats 1: the dictionary clearly helps", pass: true },
  { honest: false, old: ["c", "c", "c", "c"], neu: ["c", "c", "c", "c"], verdict: "4 ties 4: it seems useless", pass: false },
];
function Round({ r, at }) {
  const f = useCurrentFrame();
  const score = (arr) => arr.filter((k, i) => k === "c" && f >= at + 30 + i * 16).length;
  const vAt = at + 30 + 4 * 16 + 14;
  const bk = r.pass ? moveXY(f, vAt + 30, vAt + 55, 470, 430, 930, 330, 80) : moveXY(f, vAt + 30, vAt + 55, 470, 430, 1060, 470, 60);
  return (
    <>
      <Abs x={60} y={135}><WorldTag honest={r.honest} /></Abs>
      {[["old dictionary", true, r.old], ["new dictionary", false, r.neu]].map(([lab, empty, marks], row) => (
        <Abs key={row} x={60} y={210 + row * 170}>
          <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
            <Bot size={110} badge="new" mood={marks.includes("q") ? "unsure" : "happy"} />
            <Book size={62} empty={empty} />
            <div style={{ width: 150, fontSize: 24, fontWeight: 700, color: K.mute }}>{lab}</div>
            {marks.map((k, i) => <div key={i} style={{ opacity: lerp(f, at + 30 + i * 16, at + 36 + i * 16, 0, 1) }}><Mark kind={k} size={64} /></div>)}
            <div style={{ fontSize: 56, fontWeight: 900, marginLeft: 16, width: 50 }}>{score(marks)}</div>
          </div>
        </Abs>
      ))}
      <Abs x={60} y={560} o={lerp(f, vAt, vAt + 10, 0, 1)}>
        <div style={{ fontSize: 38, fontWeight: 800, color: r.pass ? K.ok : K.bad }}>{r.verdict} → {r.pass ? "handed down ✓" : "NOT handed down ✗"}</div>
      </Abs>
      {r.pass ? (
        <Abs x={1030} y={290} o={lerp(f, vAt + 20, vAt + 30, 0, 1)}><Bot size={130} badge="new" label="next generation" /></Abs>
      ) : (
        <Abs x={1040} y={440} o={lerp(f, vAt + 20, vAt + 30, 0, 1)}><Bin size={120} /></Abs>
      )}
      <Abs x={bk.x} y={bk.y} o={lerp(f, vAt + 28, vAt + 32, 0, 1)}><Book size={60} /></Abs>
    </>
  );
}
export function Quiz() {
  const f = useCurrentFrame();
  return (
    <Canvas>
      <Headline beats={[[0, 110, "First, the new dictionary must pass a test"], [110, 600, ""]]} />
      {f < 110 && (
        <>
          <Abs x={140} y={210}><div style={{ display: "flex", alignItems: "center", gap: 20 }}><Bot size={150} badge="new" /><Book size={90} empty label="old dictionary" /></div></Abs>
          <Abs x={700} y={210}><div style={{ display: "flex", alignItems: "center", gap: 20 }}><Bot size={150} badge="new" /><Book size={90} label="new dictionary" /></div></Abs>
          <Caption beats={[[10, 110, "Two newcomers play the same 4 test games. The new dictionary is kept only if its player wins MORE. A tie keeps the old one."]]} />
        </>
      )}
      {f >= 110 && f < 330 && <Round r={ROUNDS[0]} at={110} />}
      {f >= 330 && f < 560 && <Round r={ROUNDS[1]} at={330} />}
      {f >= 560 && (
        <>
          <Abs x={60} y={200}><div style={{ fontSize: 50, fontWeight: 800, lineHeight: 1.15, opacity: lerp(f, 560, 570, 0, 1) }}>The guesser didn't need the dictionary<br />to win, so the test couldn't see<br />what it was worth.</div></Abs>
          <Caption beats={[[570, 660, "Real test from the logs: start B, first hand-off. The “old dictionary” was empty: nothing had been written before."]]} />
        </>
      )}
    </Canvas>
  );
}
