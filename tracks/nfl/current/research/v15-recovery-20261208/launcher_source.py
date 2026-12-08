"""Run the offline NFL validation replay or launch the pinned SageMaker research owner."""
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--validation-only", action="store_true", help="recount outcomes and earlier-week selections offline")
    mode.add_argument("--run-owner", action="store_true", help="start the verified private research owner on SageMaker")
    mode.add_argument("--check", action="store_true", help="verify or restore the owner without running research")
    parser.add_argument("--json", action="store_true", help="write machine-readable validation results")
    parser.add_argument("--file", help="optional pinned private PYZ or delivery ZIP for --run-owner or --check")
    args = parser.parse_args()
    if args.validation_only:
        if args.file:
            parser.error("--file applies to --run-owner and --check")
        from validation import validate
        validate(args.json)
        return
    if args.json:
        parser.error("--json applies to --validation-only")
    from recover_and_launch import main as run
    run()

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"NFL V15: {type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(1)
