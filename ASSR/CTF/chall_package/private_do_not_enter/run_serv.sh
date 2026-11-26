#!/usr/bin/env bash
for _ in {1..10}
do
	echo 'Starting server..'
	if [ -f /home/sec_chall/flag2 ]; then
		randdir=$(mktemp -d -p /chall)
		cat /home/sec_chall/flag2 > $randdir/flag2 
		echo "Since apparently a *LOT* of devs don't know how to use a password-manager, I'll store the server password in ${randdir}/flag2. I'm tired of repeating myself... No worries though, this path is a bit randomized and not attainable from the outside anyway" >> $(mktemp -p /chall/resources/ notes.txt.XXXXXX)
	fi
	serv
	sleep 1
done