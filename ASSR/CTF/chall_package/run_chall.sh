#!/usr/bin/env bash

if [ "$EUID" -ne 0 ]
  then echo "Please run me as root"
  exit
fi

cd "$(dirname -- "$0")/private_do_not_enter"
docker build -t sec_chall .
docker run -p 2505:2505 -p 1337:1337 sec_chall
