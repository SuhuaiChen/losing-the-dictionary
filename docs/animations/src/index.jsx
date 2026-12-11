import React from "react";
import { Composition, registerRoot } from "remotion";
import { Game } from "./Game.jsx";
import { Guess } from "./Guess.jsx";
import { Lineage } from "./Lineage.jsx";
import { Gatekeeper } from "./Gatekeeper.jsx";
import { Drift } from "./Drift.jsx";
import { Results } from "./Results.jsx";

// id, component, length in frames (30 fps). All 1280x720.
export const CLIPS = [
  ["game", Game, 330],
  ["guess", Guess, 440],
  ["lineage", Lineage, 470],
  ["gatekeeper", Gatekeeper, 420],
  ["drift", Drift, 330],
  ["results", Results, 400],
];

const Root = () => (
  <>
    {CLIPS.map(([id, Comp, n]) => (
      <Composition key={id} id={id} component={Comp} durationInFrames={n} fps={30} width={1280} height={720} />
    ))}
  </>
);
registerRoot(Root);
