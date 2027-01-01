import json
import unittest
from agent.planner import Request, timeline
from agent.orchestrator import Agent, AgentError

class FakeBackend:
    def __init__(self, responses):
        self.responses = iter(responses)
    def generate(self, system, user):
        return next(self.responses)

def valid(request):
    return json.dumps({"setup":"Room", "prompt":"Walk slowly",
        "segments":[dict(s, action="Walk", camera="Static", continuity="Same outfit",
        audio="Room tone") for s in timeline(request)]})

class AgentTests(unittest.TestCase):
    def test_partial_segment(self):
        self.assertEqual(timeline(Request("Walk", 2.5, 2)), [
            {"start":0,"end":2},{"start":2,"end":2.5}])
    def test_repair(self):
        r = Request("Walk", 2)
        self.assertEqual(len(Agent(FakeBackend(["bad", valid(r)])).run(r)["segments"]), 2)
    def test_failure(self):
        with self.assertRaises(AgentError):
            Agent(FakeBackend(["{}"]), 0).run(Request("Walk"))
    def test_invalid_request(self):
        with self.assertRaises(ValueError):
            Request("")

if __name__ == "__main__":
    unittest.main()
