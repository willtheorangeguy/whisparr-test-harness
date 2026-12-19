.PHONY: up seed test logs down reset
up seed test logs down reset:
	python harness.py $@
