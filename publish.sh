#!/bin/sh

cd ..
arctl mcp publish geoint-services --docker-url docker.io/kcbabo --github https://github.com/kcbabo/geoint-services --push --version 0.1.0 --platform linux/amd64,linux/arm64
cd geoint-services
