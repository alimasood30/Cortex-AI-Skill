# Local AI Model Download Fit

## Check the machine before you list models

- Ask for the operating system, RAM, GPU and free disk space before you recommend a model download when you do not already know them.

- Treat a download over about 20 GB as large and ask for those specs first when any candidate is that large or larger.

- Check the stated operating system against each candidate before you send any link, and drop any candidate that cannot run on that operating system.

- Keep only candidates whose total download fits the free disk space the user reports, and state the total size before you send a link.

## Match the format to the platform

- Send MLX builds only for Mac with Apple Silicon, and never send an MLX link for a Windows or Linux machine.

- Prefer GGUF builds for an ordinary Windows or Linux PC, and name the exact quantized file such as Q4_K_M when you recommend one.

- Check the model page for the format, the file size, the runtime it needs and the hardware it needs, and use only what that page states for that model.

- Name the runtime the user needs, such as LM Studio, before you send the link, and give the matching download command only for the file you recommended.

## Present only what fits, with size and cost

- List each fitting model with its size, its format, its runtime and the RAM and disk it needs, and leave out models that do not fit.

- Say plainly when only one model runs on an ordinary PC and the others need server class RAM and GPU, and give the sizes that show why.

- Verify any deal, price or availability claim on its source page before you repeat it, and say what is still unconfirmed when the source does not confirm it.

- Correct a wrong link before the user downloads anything, name the file not to download, and give the fitting replacement in the same message.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Hugging Face](https://huggingface.co/) for model pages and downloads. Carry the exact model name and format into the page, then verify the format, the quantized file size, the runtime and the hardware needs before you send a link.

## Alternatives for better results

- Offer a smaller quantized version of the same model when the full model does not fit the RAM or disk the user has.

- Offer a hosted API or a cloud runtime when no local model fits the machine, and say what that route costs before the user chooses it.
