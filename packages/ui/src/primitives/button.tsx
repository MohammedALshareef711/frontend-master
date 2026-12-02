import type React from "react";
export function Button({children,variant="primary",...props}:React.ButtonHTMLAttributes<HTMLButtonElement>&{variant?:"primary"|"secondary"}){return <button className={variant} {...props}>{children}</button>}
