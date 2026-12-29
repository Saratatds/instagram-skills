import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, colors, ease, fonts } from "../../theme";
import { AISparkle } from "./AISparkle";

export type Status = {
  from: number;
  text: (frame: number) => string;
  done?: boolean;
};

/**
 * The AI framing device. An AI prompt bar types the day's prompt and "sends" it;
 * the bar then shrinks into a status pill docked at the top that narrates each
 * generation step (Listening → Growing → Denoising → Awakened).
 */
export const PromptBar: React.FC<{
  prompt: string;
  typeFrom: number;
  typeTo: number;
  sendAt: number;
  statuses: Status[];
  hideAt: number;
  dockY?: number;
  /** "dark" for night scenes, "paper" for light paper-craft scenes */
  variant?: "dark" | "paper";
}> = ({
  prompt,
  typeFrom,
  typeTo,
  sendAt,
  statuses,
  hideAt,
  dockY = 78,
  variant = "dark",
}) => {
  const paper = variant === "paper";
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const appear = spring({ frame, fps, config: { damping: 200 } });
  const morph = interpolate(frame, [sendAt + 4, sendAt + 26], [0, 1], {
    ...clamp,
    easing: ease.inOut,
  });
  const hide = interpolate(frame, [hideAt, hideAt + 14], [1, 0], clamp);
  if (hide <= 0) return null;

  const typed = Math.round(
    interpolate(frame, [typeFrom, typeTo], [0, prompt.length], clamp),
  );
  const caretOn = Math.floor(frame / 8) % 2 === 0;
  const press = frame >= sendAt && frame < sendAt + 5 ? 0.86 : 1;
  const ripple = interpolate(frame, [sendAt, sendAt + 18], [0, 1], clamp);

  const width = interpolate(morph, [0, 1], [920, 600]);
  const height = interpolate(morph, [0, 1], [104, 64]);
  const cy = interpolate(morph, [0, 1], [640, dockY]);
  const current = [...statuses].reverse().find((s) => frame >= s.from);

  return (
    <div
      style={{
        position: "absolute",
        left: 540 - width / 2,
        top: cy - height / 2,
        width,
        height,
        borderRadius: height / 2,
        background: paper ? "rgba(255,250,240,0.95)" : "rgba(14,16,40,0.78)",
        border: paper
          ? `2px solid ${colors.sindoor}`
          : `1.5px solid rgba(242,193,78,${0.35 + (1 - morph) * 0.25})`,
        boxShadow: paper
          ? "0 10px 0 -2px #E8D6B8, 0 16px 26px rgba(90,46,26,0.28)"
          : `0 0 ${30 + (1 - morph) * 30}px rgba(94,139,255,0.25), inset 0 1px 0 rgba(255,255,255,0.08)`,
        backdropFilter: "blur(14px)",
        display: "flex",
        alignItems: "center",
        gap: 18,
        padding: `0 ${interpolate(morph, [0, 1], [16, 26])}px 0 ${interpolate(morph, [0, 1], [30, 22])}px`,
        opacity: appear * hide,
        scale: String(0.96 + appear * 0.04),
        fontFamily: fonts.ui,
        color: paper ? "#3A2216" : colors.shankha,
      }}
    >
      <AISparkle
        size={interpolate(morph, [0, 1], [38, 28])}
        rotate={frame * (morph > 0 ? 3 : 0.6)}
        glow={6}
      />

      {/* prompt text (before send) */}
      <div
        style={{
          flex: 1,
          fontSize: 30,
          fontWeight: 500,
          whiteSpace: "nowrap",
          overflow: "hidden",
          opacity: 1 - morph * 2,
          display: morph > 0.5 ? "none" : "block",
        }}
      >
        {typed === 0 ? (
          <span style={{ opacity: 0.45 }}>Ask anything…</span>
        ) : (
          prompt.slice(0, typed)
        )}
        {frame < sendAt ? (
          <span style={{ opacity: caretOn ? 1 : 0, color: colors.gold }}>
            ▍
          </span>
        ) : null}
      </div>

      {/* status text (after send) */}
      {morph > 0.5 && current ? (
        <div
          style={{
            flex: 1,
            fontSize: 25,
            fontWeight: 500,
            letterSpacing: 0.3,
            whiteSpace: "nowrap",
            opacity: (morph - 0.5) * 2,
            color: current.done
              ? paper
                ? colors.sindoor
                : colors.gold
              : paper
                ? "#3A2216"
                : colors.shankha,
          }}
        >
          {current.text(frame)}
        </div>
      ) : null}

      {/* send button → working indicator */}
      {morph < 0.5 ? (
        <div
          style={{
            position: "relative",
            width: 64,
            height: 64,
            borderRadius: 32,
            background:
              typed >= prompt.length
                ? paper
                  ? colors.sindoor
                  : colors.gold
                : paper
                  ? "rgba(58,34,22,0.12)"
                  : "rgba(255,255,255,0.15)",
            display: "grid",
            placeItems: "center",
            scale: String(press),
            opacity: 1 - morph * 2,
          }}
        >
          <svg width={28} height={28} viewBox="0 0 24 24">
            <path
              d="M 12 19 L 12 5 M 5 12 L 12 5 L 19 12"
              stroke={paper ? "#FFFFFF" : colors.night}
              strokeWidth={2.6}
              fill="none"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
          {ripple > 0 && ripple < 1 ? (
            <div
              style={{
                position: "absolute",
                inset: -ripple * 30,
                borderRadius: "50%",
                border: `2px solid ${colors.gold}`,
                opacity: 1 - ripple,
              }}
            />
          ) : null}
        </div>
      ) : (
        <div
          style={{ display: "flex", gap: 6, opacity: current?.done ? 0 : 1 }}
        >
          {[0, 1, 2].map((i) => (
            <span
              key={i}
              style={{
                width: 8,
                height: 8,
                borderRadius: 4,
                background: colors.ai,
                opacity:
                  0.35 + 0.65 * Math.max(0, Math.sin((frame - i * 5) / 5)),
              }}
            />
          ))}
        </div>
      )}
    </div>
  );
};
