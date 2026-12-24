# merget-replay

A small public copy of three files from [omnimarket](https://github.com/OmniNode-ai/omnimarket), used to try merge queues on real changes. Nothing here is used in any product.

Each open pull request holds one real change to one of the files, as it was proposed. Pull requests are numbered in the order they first landed. The files are copied at the commit before the first change to each.

The check in `tests/` loads every `contract.yaml` the way the product does and compiles every Python file.
