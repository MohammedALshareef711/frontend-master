export type ThemeMode="light"|"dark";
export const space={xs:4,sm:8,md:12,base:16,lg:24,xl:32,"2xl":48,"3xl":64} as const;
export const radius={square:0,subtle:4,sm:8,md:12,lg:20} as const;
export const breakpoint={compact:320,tablet:768,desktop:1024,wide:1440} as const;
export const elevation={none:"none",low:"0 1px 2px rgb(16 24 40 / .06)",medium:"0 8px 24px rgb(16 24 40 / .12)"} as const;
export const motion={instant:0,fast:120,normal:220,slow:360,ease:"cubic-bezier(.2,.8,.2,1)"} as const;
export const zIndex={base:0,sticky:10,popup:20,modal:30,toast:40} as const;
export const status={success:"#17664f",warning:"#8a4b08",error:"#a22520",info:"#1748a1"} as const;
