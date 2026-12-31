import sys
from unittest.mock import MagicMock

import pytest

sys.modules["controller"] = MagicMock(Supervisor=object)

from referee.enums import LabelIDs
from referee.supervisor import RCJSoccerSupervisor


@pytest.fixture
def supervisor() -> RCJSoccerSupervisor:
    # Skip __init__, as it requires a running simulation
    supervisor = RCJSoccerSupervisor.__new__(RCJSoccerSupervisor)
    supervisor.setLabel = MagicMock()
    return supervisor


@pytest.mark.parametrize("name", ["B", "The Blues", "A Very Long Team Name"])
def test_team_name_and_score_are_aligned(
    supervisor: RCJSoccerSupervisor, name: str
):
    supervisor.draw_team_names(name, name)
    supervisor.draw_scores(3, 10)

    x_positions = {
        call.args[0]: call.args[2]
        for call in supervisor.setLabel.call_args_list
    }

    assert (
        x_positions[LabelIDs.BLUE_TEAM.value]
        == x_positions[LabelIDs.BLUE_SCORE.value]
    )
    assert (
        x_positions[LabelIDs.YELLOW_TEAM.value]
        == x_positions[LabelIDs.YELLOW_SCORE.value]
    )
