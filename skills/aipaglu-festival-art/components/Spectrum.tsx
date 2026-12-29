import React from "react";
import { noise2D } from "@remotion/noise";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, colors, fonts } from "../../theme";

/**
 * "AI listening": a live audio spectrum that rises from the sound source, then a
 * detection label that types itself (e.g. "শঙ্খধ্বনি · conch detected").
 */
export const Spectrum: React.FC<{
  x: number;
  y: number;
  width: number;
  start: number;
  end: number;
  label: string;
  labelAt: [number, number];
}> = ({ x, y, width, start, end, label, labelAt }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const env = interpolate(
    frame,
    [start, start + 10, end - 14, end],
    [0, 1, 1, 0],
    clamp,
  );
  const bars = 31;
  const gap = width / bars;

  const labelStart = start + 20;
  const pop = spring({
    frame: frame - labelStart,
    fps,
    config: { damping: 14, stiffness: 160 },
  });
  const typed = Math.round(
    interpolate(
      frame,
      [labelStart + 4, labelStart + 26],
      [0, label.length],
      clamp,
    ),
  );
  const labelOut = interpolate(frame, [end + 10, end + 24], [1, 0], clamp);

  return (
    <>
      {env > 0 ? (
        <svg width={1080} height={1350} style={{ position: "absolute" }}>
          {Array.from({ length: bars }).map((_, i) => {
            const fromCenter = Math.abs(i - (bars - 1) / 2) / ((bars - 1) / 2);
            const shape = Math.cos(fromCenter * Math.PI * 0.5) ** 1.5;
            const n =
              0.35 + 0.65 * Math.abs(noise2D("conch", i * 0.3, frame * 0.12));
            const h = 6 + 150 * shape * n * env;
            const bx = x - width / 2 + i * gap + gap * 0.2;
            return (
              <rect
                key={i}
                x={bx}
                y={y - h}
                width={gap * 0.6}
                height={h}
                rx={gap * 0.3}
                fill={i % 2 ? colors.ai : colors.aiCore}
                opacity={0.85 * env}
                style={{ filter: `drop-shadow(0 0 6px ${colors.ai})` }}
              />
            );
          })}
        </svg>
      ) : null}
      {pop > 0.01 && labelOut > 0 ? (
        <>
          <svg
            width={1080}
            height={1350}
            style={{ position: "absolute", opacity: labelOut }}
          >
            <path
              d={`M ${x + 30} ${y - 110} L ${labelAt[0]} ${labelAt[1]}`}
              stroke={colors.ai}
              strokeWidth={2}
              pathLength={1}
              strokeDasharray="1 1"
              strokeDashoffset={1 - Math.min(1, pop)}
            />
            <circle cx={x + 30} cy={y - 110} r={5} fill={colors.ai} />
          </svg>
          <div
            style={{
              position: "absolute",
              left: labelAt[0],
              top: labelAt[1],
              translate: "0 -50%",
              scale: String(pop),
              transformOrigin: "left center",
              opacity: labelOut,
              display: "flex",
              alignItems: "center",
              gap: 12,
              padding: "12px 22px",
              borderRadius: 999,
              background: "rgba(14,16,40,0.82)",
              border: "1.5px solid rgba(94,139,255,0.55)",
              boxShadow: "0 0 24px rgba(94,139,255,0.3)",
              fontFamily: fonts.ui,
              fontWeight: 500,
              fontSize: 27,
              color: colors.shankha,
              whiteSpace: "nowrap",
            }}
          >
            <span
              style={{
                width: 11,
                height: 11,
                borderRadius: 6,
                background: colors.ai,
                boxShadow: `0 0 10px ${colors.ai}`,
              }}
            />
            {label.slice(0, typed)}
          </div>
        </>
      ) : null}
    </>
  );
};
