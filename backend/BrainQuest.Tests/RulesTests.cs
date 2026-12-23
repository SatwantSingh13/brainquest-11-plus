using BrainQuest.Api;
using Xunit;
public class RulesTests {
 [Fact] public void CarryForward(){Assert.Equal((20,3),Rules.Credits(83));}
 [Theory][InlineData(9,9,"Insufficient evidence")][InlineData(10,6,"Needs practice")][InlineData(10,7,"Developing")][InlineData(10,8,"Strong")] public void Mastery(int n,int c,string value)=>Assert.Equal(value,Rules.Mastery(n,c));
 [Fact] public void WeightedScore(){Assert.Equal(75,Rules.Weighted(new[]{("English",true),("Verbal Reasoning",true),("Mathematics",true),("Non-verbal Reasoning",false)}));}
 [Fact] public void ExpiryUsesDeadline(){var end=DateTimeOffset.UtcNow;Assert.True(Rules.Expired(end,end));Assert.False(Rules.Expired(end.AddSeconds(-1),end));}
}
