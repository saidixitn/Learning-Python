import sys

if sys.argv[1:2] == ["verify"]:
    from .verify import main as verify

    sys.exit(verify(sys.argv[2:]))

from .build import main

sys.exit(main(sys.argv[1:]))
