import {Canvas} from "@react-three/fiber";
export default function Scene(){return <Canvas camera={{position:[0,0,4]}} frameloop="demand"><ambientLight intensity={1.5}/><directionalLight position={[2,2,3]}/><mesh rotation={[.4,.6,0]}><boxGeometry args={[1.2,1.2,1.2]}/><meshStandardMaterial color="#155e63"/></mesh></Canvas>}
