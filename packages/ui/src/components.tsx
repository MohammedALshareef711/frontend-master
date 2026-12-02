import React, {useId} from "react";
import * as Dialog from "@radix-ui/react-dialog";
import {Button} from "./primitives/button";
export {Button} from "./primitives/button";
export function Field({label,error,...props}:React.InputHTMLAttributes<HTMLInputElement>&{label:string;error?:string}){const id=useId();return <div className="stack"><label htmlFor={id}>{label}</label><input {...props} id={id} aria-invalid={!!error} aria-describedby={error?id+"-error":undefined}/>{error&&<span id={id+"-error"} className="error">{error}</span>}</div>}
export function Card({title,children}:{title:string;children:React.ReactNode}){return <section><h2>{title}</h2>{children}</section>}
export function Badge({children}:{children:React.ReactNode}){return <span style={{display:"inline-block",padding:"3px 8px",borderRadius:6,background:"#e0f1ec",color:"#155e63",fontWeight:600}}>{children}</span>}
export function EmptyState({title,description,action}:{title:string;description:string;action?:React.ReactNode}){return <div className="stack"><strong>{title}</strong><p>{description}</p>{action}</div>}
export function Progress({value,label}:{value:number;label:string}){return <label>{label}<progress aria-label={label} value={Math.max(0,Math.min(100,value))} max={100}/></label>}
export function ConfirmDialog({label,onConfirm}:{label:string;onConfirm:()=>void}){return <Dialog.Root><Dialog.Trigger asChild><Button variant="secondary">{label}</Button></Dialog.Trigger><Dialog.Portal><Dialog.Overlay className="backdrop"/><Dialog.Content className="popup dialog"><Dialog.Title>Confirm action</Dialog.Title><Dialog.Description>This demonstration changes local state only.</Dialog.Description><div className="row"><Dialog.Close asChild><Button variant="secondary">Cancel</Button></Dialog.Close><Dialog.Close asChild><Button onClick={onConfirm}>Confirm</Button></Dialog.Close></div></Dialog.Content></Dialog.Portal></Dialog.Root>}
