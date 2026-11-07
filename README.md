# Maple Street Tool Share

The neighborhood's shed of shared tools. Volunteers use tool_share.py to
answer the questions people ask at the shed door.

## The tools

TOOLS in tool_share.py lists every tool in shed order, the order they hang
on the wall. Each tool is a list of four strings:

    [name, kind, status, borrower]

- kind is a word like 'drill', 'saw' or 'ladder', always lowercase.
- status is 'in' (on the wall) or 'out' (someone has it).
- borrower is the neighbor who has it, or '' when the tool is in.

## What the program promises

- checked_out(tools) gives the names of every tool that is out, in shed order.
- available_tools(tools, kind) gives the names of the tools of that kind that
  are in the shed, in shed order. A kind the shed doesn't have gives [].
- who_has(tools, name) gives the borrower of the tool with that exact name,
  or None if that tool is in the shed or isn't one of ours. Names must match
  exactly, capitals included.

## Adding to the program

Read this page first. Every function's examples use TOOLS; press Run on
tool_share.py and every example should pass before you share a change.
