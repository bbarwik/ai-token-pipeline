# ai-token-pipeline

An AI-powered project built with the ai-pipeline-core framework.

This project was created with a two claude-code prompts:
```txt
Create a project using ai-pipeline-core framework. Use python-coder subtask for it.
The project should have the following flows:
1. As an input there should be InputDocument class which accepts token description, it will be a text file. Based on this text file it uses search models from flow_options, by default gpt-4o-search, you can add other search models too as option. It has a task which searches for informations about token, it has 3 iterations. Then there is a task which is creating 15-20 pages long report about this token and this is result of this flow.
2. In 2nd flow you should create a report about token history, communitiy and future plans. Use output from 1st flow and again use search models with few interactions to research each topic. Then when the research is done create research report with those 3 sections, each section should be around 5 pages long. It should be a markdown document.
3. In 3th flow use previous reports as context and do next research and report in the same way. In this case focus on: market cap, number of holders, TVL, trading venus, price history, market depth, pool addresses on blockchain, each protocol they are deployed. Create a detailed markdown report 10-15 pages long.
4. In 4th flow again use again the same approach to create a report with predictions about future price, do a lot of research first and analyze it using multiple LLM interactions and approaches. Create 5 pages long report.
5. In 5th flow use all previous documents and reports to create a final report which will be 20-30 pages long and will contain all informations from the previous steps 

Execute this plan in the following way:
1. Use pydron-coder to create a plan for entire project and file structure, save it in plan.md
2. For each of 5 flows use pydron-docer sub-agent to implement this part according to plan.md. After each implementation it should run linter and basedpyright to find any issues/errors and fix then.
3. After all is implemented run python-coder again to verify if it was all done correctly, there are no linter/basedypyright errors and program is ready to be deployed.

For each sub-agent task tell it to use ultrathink. Think before writing code, make sure it follows the rules. This is very important task, take as much steps and time as needed.
```

I had to follow it with the following prompt to make it work because it made some mistakes:
```txt
For each of 5 flows run sub-agent python-coder and each of them tell the following instructions:
1. Start by fully reading dependencies_docs/ai-pipeline-core.md, understand what is allowed and what is not
2. Review flow {task_specific_flow_name}, it's tasks, document classes and implementation, find every part of code which is not following instructions from dependencies_docs/ai-pipeline-core.md or is using things incorrectly. For example, when working with pydantic models Document.create can be used with argument provided as BaseModel and when parsing it Document.as_pydantic_model can be used. You should never use json manually. Find all of the issues like that and fix them. Make sure that documents and models from previous steps are correctly parsed.
3. Search models don't support structured output. Each time when you use search model you need to use generate, not generate_structued. If you need structured output then you can later convert research results into structured output by using smaller model like gpt-5-mini. Correct that in files you check/edit.
4. Remove usage of ModelOptions from generate and generate_structured, you should not provide options parameter, default options when this parameter is not provided are correct. Correct it in files you check/edit.
5. Run ruff and basedpyright to ensure there are no errors after you edits.
6. Tell it to think hard, use ultrathink, plan before doing anything and edit each file manually, without writing any scripts and helpers.

When you are done with sub-agents tasks make sure that ModelOptions are no longer used and search models don't use generate_structured. Removed unused features from flow_options.py, keep only settings which are used. Make sure there are no ruff and basedpyright errors and project is ready to be run, check that `python -m ai_token_pipeline` print's correctly help message.
```

## Usage

Open .devcontainer, setup .env and run with:
```bash
python -m ai_token_pipeline tokens/redstone
```

You need to create input/token_description.txt document with token details in that directory, eg. tokens/redstone/input/token_description.txt.
