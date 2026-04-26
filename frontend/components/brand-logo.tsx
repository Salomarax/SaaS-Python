import { cn } from "@/lib/utils"

interface BrandLogoProps {
  className?: string
}

export function BrandLogo({ className }: BrandLogoProps) {
  return (
    <div className={cn("grid text-left leading-tight", className)}>
      <span className="truncate font-black font-heading text-xl uppercase tracking-tighter">
        Andean
      </span>
      <span className="truncate font-bold font-heading text-primary uppercase tracking-tight">
        Compliance Ledger
      </span>
    </div>
  )
}
