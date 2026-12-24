#!/bin/bash
# SPDX-FileCopyrightText: 2026 Rihito Sakai
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

cd "$dir/robosys2026_assignment2"

source /opt/ros/jazzy/setup.bash
chmod +x cactus_throwing_gorilla plumber_dinosaur

python3 -c "import ast; ast.parse(open('cactus_throwing_gorilla').read())"
python3 -c "import ast; ast.parse(open('plumber_dinosaur').read()"

timeout 10 ./cactus_throwing_gorilla > /tmp/dino_runner.log 2>&1 &
talker_pid=$!

sleep 2

timeout 5 ros2 topic echo /map_data --once > /tmp/dino_runner_topic.log 2>&1
result=$?

kill "$talker_pid" 2>/dev/null
wait "$talker_pid" 2>/dev/null

cat /tmp/dino_runner.log
cat /tmp/dino_runner_topic.log

if [ "$result" -ne 0 ]; then
    echo "Topic test failed"
    exit 1
fi

grep -q "data:" /tmp/dino_runner_topic.log
