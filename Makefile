# Check if .env file exists and include it
ifneq (,$(wildcard .env))
    include .env
    export
endif

# Default target to run your script
run:
	python check_playlist.py