import { describe, expect, it } from "vitest"
import { cn } from "./utils"

describe("cn utility", () => {
  it("merges classes properly", () => {
    expect(cn("bg-red-500", "bg-blue-500")).toBe("bg-blue-500")
    expect(cn("px-2 py-1", { "opacity-50": true })).toBe("px-2 py-1 opacity-50")
  })
})
