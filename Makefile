# Check if .env file exists and include it
ifneq (,$(wildcard .env))
    include .env
    export
endif

# Default target
run:
	python3 check_playlist.py