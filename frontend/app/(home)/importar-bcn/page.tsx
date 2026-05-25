import { Button } from "@/components/ui/button"

export default function Page() {
  return (
    <div className="flex min-h-svh p-6">
      <div className="flex min-w-0 max-w-md flex-col gap-4">
        <div>
          <h1 className="scroll-m-20 text-balance font-extrabold text-4xl tracking-tight">
            Importar BCN
          </h1>
          <p className="leading-7 [&:not(:first-child)]:mt-6">
            Importar archivos BCN
          </p>
          <p className="leading-7 [&:not(:first-child)]:mt-6">
            Arrastra los archivos BCN al recuadro para importarlos
          </p>
          <Button className="mt-2">Button</Button>
        </div>
        <p className="font-mono text-muted-foreground text-sm">
          (Press <kbd>d</kbd> to toggle dark mode)
        </p>
      </div>
    </div>
  )
}
