"use client"

import {
  IdentificationBadgeIcon,
  LockIcon,
  ScalesIcon,
} from "@phosphor-icons/react"
import { BrandLogo } from "@/components/brand-logo"
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { Field, FieldGroup, FieldLabel } from "@/components/ui/field"
import { Input } from "@/components/ui/input"
import { cn } from "@/lib/utils"

export function LoginForm({
  className,
  ...props
}: React.ComponentProps<"div">) {
  return (
    <div className={cn("flex flex-col gap-0", className)} {...props}>
      <div className="mb-12 flex items-end justify-between border-primary border-b-2 pb-4">
        <BrandLogo className="[&>span:first-child]:text-3xl [&>span:last-child]:text-xl" />
        <div className="text-right">
          <span className="block font-bold text-[0.6875rem] text-muted-foreground uppercase tracking-widest">
            Secure Portal
          </span>
          <span className="block font-medium font-mono text-[0.6875rem] text-muted-foreground tracking-widest">
            v4.1.0
          </span>
        </div>
      </div>

      <Card className="relative overflow-visible ring-1 ring-border">
        <div className="absolute top-0 left-0 h-full w-1 bg-primary" />

        <CardContent className="px-8 py-8">
          <form className="space-y-6">
            <FieldGroup>
              <Field>
                <FieldLabel
                  htmlFor="rut"
                  className="font-bold text-[0.6875rem] uppercase tracking-[0.05em]"
                >
                  RUT de la Organización
                </FieldLabel>
                <div className="relative">
                  <div className="pointer-events-none absolute inset-y-0 left-0 flex items-center pl-3">
                    <IdentificationBadgeIcon className="size-4 text-muted-foreground" />
                  </div>
                  <Input
                    id="rut"
                    name="rut"
                    type="text"
                    placeholder="12.345.678-5"
                    required
                    className="h-10 pl-10 font-mono text-sm placeholder:font-sans placeholder:text-muted-foreground"
                  />
                </div>
              </Field>

              <Field>
                <div className="flex items-center justify-between">
                  <FieldLabel
                    htmlFor="password"
                    className="font-bold text-[0.6875rem] uppercase tracking-[0.05em]"
                  >
                    Contraseña
                  </FieldLabel>
                  <a
                    href="/forgot-password"
                    className="font-bold text-[0.6875rem] text-primary uppercase tracking-[0.05em] transition-colors hover:text-primary/80"
                  >
                    ¿Olvidó su clave?
                  </a>
                </div>
                <div className="relative">
                  <div className="pointer-events-none absolute inset-y-0 left-0 flex items-center pl-3">
                    <LockIcon className="size-4 text-muted-foreground" />
                  </div>
                  <Input
                    id="password"
                    name="password"
                    type="password"
                    placeholder="••••••••"
                    required
                    className="h-10 pl-10 text-sm placeholder:text-muted-foreground"
                  />
                </div>
              </Field>

              <div className="flex items-center pt-2">
                <input
                  id="remember-me"
                  name="remember-me"
                  type="checkbox"
                  className="size-4 rounded-none border border-border bg-background text-primary focus:ring-primary"
                />
                <label htmlFor="remember-me" className="ml-2 block text-sm">
                  Recordar Sesión
                </label>
              </div>

              <Button
                type="submit"
                size="lg"
                className="mt-4 w-full py-3 font-bold text-sm uppercase tracking-widest"
              >
                Iniciar Sesión
              </Button>
            </FieldGroup>
          </form>
        </CardContent>
      </Card>

      <div className="mt-8 flex flex-col items-center gap-2 text-center">
        <div className="flex items-center gap-2 text-muted-foreground">
          <ScalesIcon className="size-3.5" />
          <p className="font-medium text-[0.6875rem] uppercase tracking-widest">
            Sistema Protegido bajo Ley N° 19.628
          </p>
        </div>
        <p className="font-medium text-[0.6875rem] text-muted-foreground uppercase tracking-widest">
          Uso Exclusivo Institucional
        </p>
      </div>
    </div>
  )
}
