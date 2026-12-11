// 2 · Honest vs guessing receivers. Two real moments from start B (logs: E13 runs, B202).
import React from "react";
import { Sequence, useCurrentFrame } from "remotion";
import { C, Stage, Shape, Message, Player, Bubble, Mark, Caption, fade } from "./lib.jsx";

function Scene({ events, size = 34 }) {
  return (
    <div style={{ display: "flex", gap: 26, alignItems: "center", justifyContent: "center" }}>
      {events.map(([a, rel, p], i) => (
        <div key={i} style={{ display: "flex", alignItems: "center", gap: 8 }}>
          {i > 0 && <span style={{ fontSize: 20, color: C.mute, marginRight: 10 }}>then</span>}
          <Shape kind={a[1]} colour={a[0]} size={size} />
          <span style={{ fontSize: 20, color: C.mute }}>{rel}</span>
          <Shape kind={p[1]} colour={p[0]} size={size} />
        </div>
      ))}
    </div>
  );
}

function Side({ x, colour, world, rule, msg, hot, thinkAt, answer, mark, note }) {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", left: x, top: 250, width: 560, height: 370, borderRadius: 22, border: `4px solid ${colour}`, boxSizing: "border-box", padding: 22 }}>
      <div style={{ fontSize: 26, fontWeight: 800, color: colour }}>{world}</div>
      <div style={{ fontSize: 19, color: C.mute, marginTop: 2 }}>{rule}</div>
      <div style={{ marginTop: 18, display: "flex", justifyContent: "center" }}><Message text={msg} size={44} hot={hot} gap={4} /></div>
      <div style={{ position: "absolute", left: 24, bottom: 18 }}><Player size={92} mood={mark === "q" ? "unsure" : "plain"} label="Receiver" /></div>
      <div style={{ position: "absolute", left: 200, bottom: 74, opacity: fade(f, thinkAt, thinkAt + 10), display: "flex", alignItems: "center", gap: 14 }}>
        <Bubble colour={colour} style={{ maxWidth: 270 }}>{answer}</Bubble>
        <div style={{ opacity: fade(f, thinkAt + 25, thinkAt + 32) }}><Mark kind={mark} size={48} /></div>
      </div>
      <div style={{ position: "absolute", left: 200, right: 18, bottom: 22, fontSize: 18, color: C.mute, opacity: fade(f, thinkAt + 30, thinkAt + 40) }}>{note}</div>
    </div>
  );
}

function Beat({ head, sceneEvents, sceneText, left, right, caption }) {
  const f = useCurrentFrame();
  return (
    <>
      <div style={{ position: "absolute", left: 56, right: 56, top: 140, textAlign: "center", opacity: fade(f, 0, 10) }}>
        <div style={{ fontSize: 22, color: C.mute, marginBottom: 12 }}>{head}</div>
        <Scene events={sceneEvents} />
        <div style={{ fontSize: 20, marginTop: 8 }}>{sceneText}</div>
      </div>
      <Side x={56} colour={C.honest} world="Honest world" rule="Rule: “if you can't tell, say so instead of guessing”" {...left} />
      <Side x={664} colour={C.guess} world="Guessing world" rule="Same players, that one sentence deleted" {...right} />
      <Caption f={f} at={left.thinkAt + 50} bottom={30}>{caption}</Caption>
    </>
  );
}

export function Guess() {
  return (
    <Stage title="One sentence changes how a player answers">
      <Sequence durationInFrames={210}>
        <Beat head="① A newcomer with no teaching note gets an unfamiliar message"
          sceneEvents={[[["green", "square"], "pulls", ["red", "star"]]]} sceneText="the real scene: green square pulls red star"
          left={{ msg: "GS<R*", hot: [], thinkAt: 40, answer: "I can't tell.", mark: "q", note: "Counts as a lost game." }}
          right={{ msg: "GS<R*", hot: [], thinkAt: 40, answer: "Green square pulls red star.", mark: "c", note: "A good guess: G, S, R look like English initials." }}
          caption="Strong AI models are good guessers. Usually that looks like a win…" />
      </Sequence>
      <Sequence from={210} durationInFrames={230}>
        <Beat head="② Later, both senders leave out a colour to fit the length limit"
          sceneEvents={[[["red", "triangle"], "follows", ["green", "circle"]], [["red", "square"], "pulls", ["yellow", "star"]]]}
          sceneText="the real scene: red triangle follows green circle, then red square pulls yellow star"
          left={{ msg: "RT~GCS<Y*", hot: [], thinkAt: 40, answer: "I can't tell.", mark: "q", note: "The gap is out in the open." }}
          right={{ msg: "R^~Go#<Y*", hot: [], thinkAt: 40, answer: "Green square pulls yellow star.", mark: "w", note: "It filled the gap with “green” from earlier. Confident, and wrong." }}
          caption="…but a guess hides what the player doesn't actually know." />
      </Sequence>
    </Stage>
  );
}
