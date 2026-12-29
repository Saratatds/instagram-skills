import React from "react";
import { Img, interpolate, useCurrentFrame } from "remotion";
import { clamp } from "../../theme";

export const DIFFUSION_STEPS = 50;

/** Current denoising step (1 → 50) for a reveal running from `start` to `end`. */
export const diffusionStep = (frame: number, start: number, end: number) =>
  Math.max(
    1,
    Math.round(
      interpolate(frame, [start, end], [1, DIFFUSION_STEPS], {
        ...clamp,
        easing: (t) => 1 - (1 - t) ** 1.6,
      }),
    ),
  );

/**
 * Reveals an image the way a diffusion model generates one: from colour noise,
 * through coarse blocks and blur, to full detail. Renders inside its parent
 * box (absolute, full size).
 */
export const DiffusionReveal: React.FC<{
  src: string;
  size: number;
  start: number;
  end: number;
}> = ({ src, size, start, end }) => {
  const frame = useCurrentFrame();
  const step = diffusionStep(frame, start, end);
  const t = (step - 1) / (DIFFUSION_STEPS - 1); // 0 → 1
  // resolution doubles every few steps: 6 px → full size
  const res = Math.min(size, Math.round(6 * 2 ** (t * 7.2)));
  const pixelated = res < size * 0.9;
  const noise = Math.max(0, 1 - t * 1.25) ** 0.9;
  const blur = (1 - t) * 10;
  const sat = 0.35 + t * 0.65;

  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden" }}>
      {pixelated ? (
        <div
          style={{
            position: "absolute",
            left: 0,
            top: 0,
            width: res,
            height: res,
            scale: String(size / res),
            transformOrigin: "0 0",
            filter: `blur(${blur * (res / size)}px) saturate(${sat})`,
          }}
        >
          <Img
            src={src}
            style={{ width: res, height: res, imageRendering: "pixelated" }}
          />
        </div>
      ) : (
        <Img
          src={src}
          style={{
            position: "absolute",
            inset: 0,
            width: "100%",
            height: "100%",
            filter: `blur(${blur}px) saturate(${sat})`,
          }}
        />
      )}
      {noise > 0 ? (
        <svg
          width={size}
          height={size}
          style={{
            position: "absolute",
            inset: 0,
            opacity: noise,
            mixBlendMode: "normal",
          }}
        >
          <filter id={`dn${step}`} x="0" y="0" width="100%" height="100%">
            <feTurbulence
              type="fractalNoise"
              baseFrequency={0.9 - t * 0.3}
              numOctaves={2}
              seed={step}
            />
            <feColorMatrix values="1.6 0 0 0 -0.25  0 1.4 0 0 -0.25  0 0 1.8 0 -0.25  0 0 0 0 1" />
          </filter>
          <rect width={size} height={size} filter={`url(#dn${step})`} />
        </svg>
      ) : null}
    </div>
  );
};
