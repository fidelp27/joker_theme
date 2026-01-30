"""
The Joker's Python Chaos Module
Why so serious? Let's add some color to your Python!
"""

from typing import List, Dict, Optional
import random
import asyncio
from datetime import datetime


class ChaosAgent:
    """A chaotic agent inspired by the Joker"""
    
    def __init__(self, name: str, chaos_level: int = 10):
        self.name = name
        self.chaos_level = chaos_level
        self._schemes: List[Dict] = []
        self._laugh_count = 0
    
    def introduce(self) -> str:
        """Introduce the agent of chaos"""
        greeting = f"I'm {self.name}, and I'm an agent of CHAOS!"
        print(greeting)
        return greeting
    
    @property
    def schemes(self) -> List[Dict]:
        """Get all schemes"""
        return self._schemes
    
    @staticmethod
    def generate_laugh(intensity: int = 1) -> str:
        """Generate a maniacal laugh"""
        laughs = ["Ha", "He", "Ho", "Haha", "HAHAHA"]
        result = " ".join(random.choice(laughs) for _ in range(intensity))
        return f"{result}!"
    
    def create_scheme(self, name: str, target: str = "Gotham") -> Dict:
        """Create a new chaotic scheme"""
        scheme = {
            "name": name,
            "target": target,
            "success": random.random() > 0.5,
            "timestamp": datetime.now().isoformat(),
            "chaos_factor": self.chaos_level * random.uniform(0.5, 1.5)
        }
        self._schemes.append(scheme)
        return scheme
    
    def calculate_chaos_index(self) -> float:
        """Calculate total chaos index"""
        base_chaos = self.chaos_level * 10
        scheme_bonus = len(self._schemes) * 5
        laugh_bonus = self._laugh_count * 2
        
        total = base_chaos + scheme_bonus + laugh_bonus
        return round(total, 2)
    
    async def execute_plan(self, steps: List[str]) -> Dict:
        """Execute a master plan asynchronously"""
        results = []
        
        try:
            for step in steps:
                result = await self._execute_step(step)
                results.append(result)
            
            return {
                "success": True,
                "message": "Chaos reigns supreme!",
                "results": results
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Batman interfered: {str(e)}",
                "results": results
            }
    
    async def _execute_step(self, step: str) -> str:
        """Execute a single step of the plan"""
        await asyncio.sleep(0.5)  # Simulate work
        
        if random.random() > 0.3:
            return f"✓ {step} - SUCCESS"
        else:
            raise Exception(f"✗ {step} - FAILED")


# Constants
GOTHAM_LOCATION = {"lat": 40.7128, "lng": -74.0060}
MAX_CHAOS = 100
JOKER_QUOTES = [
    "Why so serious?",
    "Madness is like gravity, all it takes is a little push!",
    "I'm not a monster. I'm just ahead of the curve."
]


def main():
    """Main chaos function"""
    # Create the Joker
    joker = ChaosAgent("The Joker", chaos_level=99)
    
    # Introduce chaos
    joker.introduce()
    
    # Create some schemes
    schemes = [
        joker.create_scheme("Bank Heist", "Gotham National Bank"),
        joker.create_scheme("Gas Attack", "City Hall"),
        joker.create_scheme("Prison Break", "Arkham Asylum")
    ]
    
    # Generate laughs
    for i in range(1, 6):
        print(ChaosAgent.generate_laugh(i))
    
    # Calculate chaos
    chaos_index = joker.calculate_chaos_index()
    print(f"\n🃏 Chaos Index: {chaos_index}")
    
    # List comprehension showcase
    successful_schemes = [s for s in schemes if s["success"]]
    high_chaos_schemes = [s for s in schemes if s["chaos_factor"] > 50]
    
    # Dictionary comprehension
    scheme_summary = {s["name"]: s["success"] for s in schemes}
    
    # Display results
    print(f"\nSuccessful Schemes: {len(successful_schemes)}/{len(schemes)}")
    print(f"High Chaos Schemes: {len(high_chaos_schemes)}")
    
    # F-string formatting
    status = "MAXIMUM CHAOS!" if chaos_index > 500 else "Needs more mayhem"
    print(f"\n{'='*50}")
    print(f"Status: {status}")
    print(f"{'='*50}\n")
    
    # Quote
    print(f"💭 {random.choice(JOKER_QUOTES)}")


if __name__ == "__main__":
    main()
