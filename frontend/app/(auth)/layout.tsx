import Image from "next/image"
import type React from "react"

export default function AuthLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <div className="relative min-h-svh w-full overflow-hidden">
      <div className="absolute inset-0 -z-10">
        <Image
          src="/images/login-background.webp"
          alt="Login Background"
          fill
          priority
          className="object-cover"
          quality={100}
        />
      </div>

      <main className="flex min-h-svh w-full items-center justify-center p-6 md:p-10">
        {children}
      </main>
    </div>
  )
}
