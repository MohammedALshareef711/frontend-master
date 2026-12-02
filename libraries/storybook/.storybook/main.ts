import type { StorybookConfig } from "@storybook/react-vite";
const config:StorybookConfig={stories:["../src/**/*.stories.tsx"],framework:{name:"@storybook/react-vite",options:{}},async viteFinal(config){return {...config,resolve:{...config.resolve,dedupe:["react","react-dom","react/jsx-runtime"]},server:{...config.server,fs:{allow:["../.."]}}}}};
export default config;
