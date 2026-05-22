#!/usr/bin/env bash

# loev2d_main
# Author: jcolours
# Date: 2026-05-16
# Description: Module to move some of the clutter from the main script mana.sh

main() {
  touch -a main.lua

  # Header
  echo "--- main.lua" >>main.lua
  echo "--- Description: This is the main file that runs the game" >>main.lua

  echo >>main.lua

  # Load
  echo "--- Load some default values for an object" >>main.lua
  echo "function love.load()" >>main.lua
  echo -e "\tx, y, w, h = 20, 20, 20, 20" >>main.lua
  echo "end" >>main.lua

  echo >>main.lua

  # Update
  echo "--- Do something with loaded objects and variables" >>main.lua
  echo "function love.update(dt)" >>main.lua
  echo -e "\tx = x + 1" >>main.lua
  echo "end" >>main.lua

  echo >>main.lua

  # Draw
  echo "--- Whenever love.update(dt) is called this is called to draw the updates onto the screen" >>main.lua
  echo "function love.draw()" >>main.lua
  echo -e "\tlove.graphics.print(\"Hello World!\", 400, 300)" >>main.lua
  echo "end" >>main.lua

  exit 0 # status success
}

main
