# CHANGELOG

## Unreleased

* Features
  * [#143](https://github.com/robocup-junior/rcj-soccersim/pull/143) Update Webots from R2023b to R2025a
  * [#148](https://github.com/robocup-junior/rcj-soccersim/pull/148) Update Webots from R2025a to R2027a
* Bug fixes
  * [#149](https://github.com/robocup-junior/rcj-soccersim/pull/149) Align blue team's score with its name
* Other
  * [#146](https://github.com/robocup-junior/rcj-soccersim/pull/146) Update development tooling to Python 3.14 and manage dependencies with uv
  * **BREAKING** [#146](https://github.com/robocup-junior/rcj-soccersim/pull/146) Run Docker games on Python 3.14 with `numpy` 2.5.5 and `scipy` 1.18.1

## v2.2

* Features
  * **BREAKING** [#141](https://github.com/robocup-junior/rcj-soccersim/pull/141) Change the message format sent between Emitter and Receiver
  * [#141](https://github.com/robocup-junior/rcj-soccersim/pull/141) Update Webots from R2022a to R2023b
* Other
  * [#141](https://github.com/robocup-junior/rcj-soccersim/pull/141) Update development requirements

## v2.1

* Features
  * **BREAKING** [#129](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/129) Set TIME STEP to 32 for robot controllers, ball and supervisor
* Refactoring
  * [#128](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/128) Move enums to enums.py
* Other
  * [#135](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/135) Rename soccer-sim to soccersim
  * [#133](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/133) Workaround for the relocation bug
    (so the robots won't fall over)

## v2.0

* Features
  * **BREAKING**: [#125](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/125) Update Webots to R2022a - 
    the coordinate system has changed
  * **BREAKING**: [#117](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/117) Add GPS, Compass and IR Ball sensors -
    robots do not get the exact position of the ball and other robots.
  * [#121](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/121) Add DistanceSensors of type sonar
  * [#90](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/90) Add inter-robot communication
* Refactoring
  * [#123](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/123) Add unittests
  * [#120](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/120) Split Referee and Supervisor
  * [#51](https://github.com/RoboCupJuniorTC/rcj-soccersim/pull/51) Add code style checkers and setup CI
* Other
  * Documentation updates

## v1.0

* Initial version
