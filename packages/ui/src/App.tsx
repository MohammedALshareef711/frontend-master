import React,{useState} from "react";
import {Popover} from "@base-ui/react/popover";
import {Switch} from "react-aria-components";
import {CheckCircle, Bell} from "lucide-react";
import {IconLayoutDashboard} from "@tabler/icons-react";
import {useForm} from "react-hook-form";
import {z} from "zod";
import {zodResolver} from "@hookform/resolvers/zod";
import {Button,Field,Card,Badge,EmptyState,Progress,ConfirmDialog} from "./components";
const schema=z.object({email:z.string().email("Enter a valid email address")});
type Values=z.infer<typeof schema>;
export default function App(){
 const [message,setMessage]=useState(""),[rtl,setRtl]=useState(false),[selected,setSelected]=useState(false);
 const {register,handleSubmit,formState:{errors}}=useForm<Values>({resolver:zodResolver(schema)});
 return <main className="root" dir={rtl?"rtl":"ltr"} lang={rtl?"ar":"en"}><p>FRONTEND MASTER / UI COMPONENT LAB</p><h1>{rtl?"مختبر المكونات":"Interface foundations."}</h1><p>Isolated React UI libraries with real interactions and original styling.</p><div className="row"><Button onClick={()=>setRtl(v=>!v)}>RTL / LTR</Button><Badge>Local demo</Badge><IconLayoutDashboard aria-hidden="true"/><CheckCircle aria-hidden="true"/></div>
 <div className="grid"><Card title="Form validation"><form className="stack" onSubmit={handleSubmit(v=>setMessage("Validated locally: "+v.email))}><Field label="Email" type="email" {...register("email")} error={errors.email?.message}/><Button type="submit">Validate</Button></form></Card>
 <Card title="Accessible primitives"><div className="stack"><ConfirmDialog label="Radix dialog" onConfirm={()=>setMessage("Confirmed")}/><Popover.Root><Popover.Trigger><Bell size={18} aria-hidden="true"/>Base UI notifications</Popover.Trigger><Popover.Portal><Popover.Positioner sideOffset={8}><Popover.Popup className="popup"><Popover.Title>Notifications</Popover.Title><Popover.Description>No pending alerts.</Popover.Description></Popover.Popup></Popover.Positioner></Popover.Portal></Popover.Root><Switch isSelected={selected} onChange={setSelected}>{selected?"Enabled":"Disabled"}</Switch></div></Card></div>
 <Card title="State patterns"><Progress value={64} label="Completion"/><EmptyState title="No results" description="Change your search or add an item." action={<Button variant="secondary" onClick={()=>setMessage("Filter cleared")}>Clear filter</Button>}/></Card><p role="status">{message}</p></main>
}
