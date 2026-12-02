// @vitest-environment jsdom
import React from "react";
import {afterEach,expect,test,vi} from "vitest";
import {cleanup,fireEvent,render,screen} from "@testing-library/react";
import {Button,Field,EmptyState} from "./components";
afterEach(cleanup);
test("button action",()=>{const click=vi.fn();render(<Button onClick={click}>Save</Button>);fireEvent.click(screen.getByRole("button",{name:"Save"}));expect(click).toHaveBeenCalledTimes(1)});
test("field label and error",()=>{render(<Field label="Email" error="Invalid"/>);expect(screen.getByLabelText("Email").getAttribute("aria-invalid")).toBe("true");expect(screen.getByText("Invalid")).toBeTruthy()});
test("empty state",()=>{render(<EmptyState title="No results" description="Change your filter"/>);expect(screen.getByText("No results")).toBeTruthy()});
