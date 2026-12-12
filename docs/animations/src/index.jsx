import React from "react";
import { Composition, Still, registerRoot } from "remotion";
import { Loop, Game2, Relay, Sentence, Quiz } from "./setup.jsx";
import { Grow, Design, Poster, Scoreboard, Banner } from "./extra.jsx";
import { Hero, Dropped, Outsider, Drift2, Smarter, Trade, WrongDict } from "./results.jsx";
import { Talk, TALK_FRAMES } from "./talk.jsx";

// id, component, length in frames (30 fps). All 1280x720. Order = order in the README.
export const CLIPS = [
  ["hero", Hero, 780],
  ["loop", Loop, 330],
  ["game", Game2, 360],
  ["grow", Grow, 700],
  ["relay", Relay, 470],
  ["sentence", Sentence, 460],
  ["quiz", Quiz, 660],
  ["dropped", Dropped, 380],
  ["outsider", Outsider, 330],
  ["drift", Drift2, 450],
  ["smarter", Smarter, 360],
  ["trade", Trade, 330],
  ["wrong", WrongDict, 400],
  ["design", Design, 720],
];

// still images: id, component, width, height
export const STILLS = [
  ["poster", Poster, 1600, 940],
  ["scoreboard", Scoreboard, 1600, 820],
  ["banner", Banner, 1800, 600],
];

const Root = () => (
  <>
    {CLIPS.map(([id, Comp, n]) => (
      <Composition key={id} id={id} component={Comp} durationInFrames={n} fps={30} width={1280} height={720} />
    ))}
    <Composition id="talk" component={Talk} durationInFrames={TALK_FRAMES} fps={30} width={1920} height={1080} />
    {STILLS.map(([id, Comp, w, h]) => <Still key={id} id={id} component={Comp} width={w} height={h} />)}
  </>
);
registerRoot(Root);
