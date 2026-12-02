import type {Meta,StoryObj} from "@storybook/react-vite";
import {Button} from "../../../packages/ui/src/primitives/button";
const meta={title:"Foundations/Button",component:Button,args:{children:"Continue"}} satisfies Meta<typeof Button>;
export default meta;
type Story=StoryObj<typeof meta>;
export const Primary:Story={args:{variant:"primary"}};
export const Secondary:Story={args:{variant:"secondary"}};
export const Disabled:Story={args:{disabled:true}};
