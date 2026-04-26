"use client"

import {
  CloudArrowDownIcon,
  HouseIcon,
  ScalesIcon,
  SignOutIcon,
  UserIcon,
} from "@phosphor-icons/react"
import Link from "next/link"
import { usePathname } from "next/navigation"
import { BrandLogo } from "@/components/brand-logo"
import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
} from "@/components/ui/sidebar"
import { cn } from "@/lib/utils"

const navItems = [
  { href: "/dashboard", label: "Dashboard", icon: HouseIcon },
  { href: "/normativas", label: "Normativas", icon: ScalesIcon },
  { href: "/importar-bcn", label: "Importar BCN", icon: CloudArrowDownIcon },
]

const footerItems = [
  { href: "/perfil", label: "Mi Perfil", icon: UserIcon },
  { href: "/login", label: "Cerrar Sesión", icon: SignOutIcon }, // TODO: Add logout functionality
]

export function AppSidebar() {
  const pathname = usePathname()

  return (
    <Sidebar>
      <SidebarHeader className="border-sidebar-border border-b">
        <SidebarMenu>
          <SidebarMenuItem>
            <SidebarMenuButton size="lg" render={<Link href="/" />}>
              <BrandLogo />
            </SidebarMenuButton>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarHeader>
      <SidebarContent>
        <SidebarGroup>
          <SidebarGroupLabel>Navegación</SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu>
              {navItems.map(({ href, label, icon: Icon }) => {
                const isActive = pathname === href
                return (
                  <SidebarMenuItem
                    key={href}
                    className={cn(
                      "border-transparent border-l-2 transition-colors",
                      isActive && "border-sidebar-primary"
                    )}
                  >
                    <SidebarMenuButton
                      isActive={isActive}
                      render={<Link href={href} />}
                    >
                      <Icon />
                      <span>{label}</span>
                    </SidebarMenuButton>
                  </SidebarMenuItem>
                )
              })}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
      </SidebarContent>
      <SidebarFooter className="border-sidebar-border border-t">
        <SidebarMenu>
          {footerItems.map(({ href, label, icon: Icon }) => {
            const isActive = pathname === href
            return (
              <SidebarMenuItem
                key={href}
                className={cn(
                  "border-transparent border-l-2 transition-colors",
                  isActive && "border-sidebar-primary"
                )}
              >
                <SidebarMenuButton
                  isActive={isActive}
                  render={<Link href={href} />}
                >
                  <Icon />
                  <span>{label}</span>
                </SidebarMenuButton>
              </SidebarMenuItem>
            )
          })}
        </SidebarMenu>
      </SidebarFooter>
    </Sidebar>
  )
}
