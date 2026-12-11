import React from "react";
import { Composition, registerRoot } from "remotion";
import { Loop, Game2, Relay, Sentence, Quiz } from "./setup.jsx";
import { Hero, Dropped, Outsider, Drift2, Smarter, Trade, WrongDict } from "./results.jsx";

// id, component, length in frames (30 fps). All 1280x720. Order = order in the README.
export const CLIPS = [
  ["hero", Hero, 780],
  ["loop", Loop, 330],
  ["game", Game2, 360],
  ["relay", Relay, 470],
  ["sentence", Sentence, 460],
  ["quiz", Quiz, 660],
  ["dropped", Dropped, 380],
  ["outsider", Outsider, 330],
  ["drift", Drift2, 450],
  ["smarter", Smarter, 360],
  ["trade", Trade, 330],
  ["wrong", WrongDict, 400],
];

const Root = () => (
  <>
    {CLIPS.map(([id, Comp, n]) => (
      <Composition key={id} id={id} component={Comp} durationInFrames={n} fps={30} width={1280} height={720} />
    ))}
  </>
);
registerRoot(Root);
