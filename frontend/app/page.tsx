import Link from "next/link"
import { Button } from "@/components/ui/button"

export default function Page() {
  return (
    <div className="flex min-h-svh p-6">
      <div className="flex min-w-0 max-w-md flex-col gap-4">
        <div>
          <h1 className="scroll-m-20 text-balance font-extrabold text-4xl tracking-tight">
            Project ready!
          </h1>
          <p className="leading-7 [&:not(:first-child)]:mt-6">
            You may now add components and start building.
          </p>
          <p className="leading-7 [&:not(:first-child)]:mt-6">
            We&apos;ve already added the button component for you.
          </p>
          <Link href={"/login"}>
            <Button className="mt-2">Login</Button>
          </Link>
        </div>
        <p className="font-mono text-muted-foreground text-sm">
          (Press <kbd>d</kbd> to toggle dark mode)
        </p>
      </div>
    </div>
  )
}
