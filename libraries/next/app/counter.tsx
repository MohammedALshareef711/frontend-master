"use client";
import {useState} from "react";
export default function Counter(){const [count,setCount]=useState(0);return <section><h2>Client interaction</h2><button onClick={()=>setCount(v=>v+1)}>Increment</button><p role="status">Count: {count}</p></section>}
