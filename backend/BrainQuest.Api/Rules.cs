using System.Xml;
using System.Xml.Linq;
using System.Text.RegularExpressions;
namespace BrainQuest.Api;
public static class Rules {
 public static readonly string[] Subjects=["English","Verbal Reasoning","Mathematics","Non-verbal Reasoning"];
 public static readonly SectionSpec[] DefaultSections=[new("English",20,20,1),new("Verbal Reasoning",30,30,1),new("Mathematics",25,30,2),new("Non-verbal Reasoning",25,20,2)];
 public static bool Valid(QuestionInput q)=> !string.IsNullOrWhiteSpace(q.Id)&&q.Id.Length<=64&&Subjects.Contains(q.Subject)&&new[]{"Easy","Medium","Hard"}.Contains(q.Difficulty)&&!string.IsNullOrWhiteSpace(q.Question)&&!string.IsNullOrWhiteSpace(q.Topic)&&!string.IsNullOrWhiteSpace(q.Subtopic)&&q.Options is {Length:4 or 5}&&q.Options.All(x=>!string.IsNullOrWhiteSpace(x))&&q.Options.Distinct(StringComparer.OrdinalIgnoreCase).Count()==q.Options.Length&&q.Correct>=0&&q.Correct<q.Options.Length&&!string.IsNullOrWhiteSpace(q.Explanation)&&!string.IsNullOrWhiteSpace(q.Source)&&!string.IsNullOrWhiteSpace(q.Licence)&&q.ExpectedSeconds>0&&q.ExpectedSeconds<=3600&&(q.Diagram is null||SafeSvg(q.Diagram))&&(q.OptionDiagrams is null||(q.OptionDiagrams.Length==q.Options.Length&&q.OptionDiagrams.All(SafeSvg)))&&q.Version>0&&(q.AnswerCheck is "rule_verified" or "human_review_required")&&ValidAllocation(q);
 // Only an intentionally small allowlist of inert SVG shapes/attributes is accepted.
 public static bool ValidAllocation(QuestionInput q){
  if(q.ReservedDay is null)return q.ReservedSection is null&&q.ReservedOrder is null;
  if(q.ReservedDay is <1 or >15||q.ReservedSection is null or <0 or >3||q.ReservedOrder is null)return false;
  var section=DefaultSections[q.ReservedSection.Value];
  return q.Subject==section.Subject&&q.ReservedOrder>=0&&q.ReservedOrder<section.Count;
 }
 public static bool SafeSvg(string input){
  if(string.IsNullOrWhiteSpace(input)||input.Length>40000||input.Contains("<!")||input.Contains("<?")||input.Contains('&'))return false;
  try{
   using var reader=XmlReader.Create(new StringReader(input),new XmlReaderSettings{DtdProcessing=DtdProcessing.Prohibit,XmlResolver=null,MaxCharactersInDocument=40000});
   var d=XDocument.Load(reader);XNamespace ns="http://www.w3.org/2000/svg";if(d.Root?.Name!=ns+"svg")return false;
   var tags=new HashSet<string>{"svg","g","rect","circle","path","text"};
   var nums=new HashSet<string>{"x","y","width","height","cx","cy","r","rx","stroke-width","font-size"};
   foreach(var el in d.Root.DescendantsAndSelf()){
    if(el.Name.Namespace!=ns||!tags.Contains(el.Name.LocalName))return false;
    foreach(var a in el.Attributes()){
     var k=a.Name.LocalName;var v=a.Value;if(a.IsNamespaceDeclaration){if(v!=ns.NamespaceName)return false;continue;}if(a.Name.Namespace!=XNamespace.None)return false;
     bool Is(string pattern)=>Regex.IsMatch(v,pattern,RegexOptions.CultureInvariant,TimeSpan.FromMilliseconds(50));
     var valid=nums.Contains(k)?Is(@"^-?[0-9]+(?:\.[0-9]+)?$"):k switch{
      "fill" or "stroke"=>Is(@"^#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?$"),
      "viewBox"=>Is(@"^[0-9. -]+$"),
      "transform"=>Is(@"^(?:translate|scale|rotate)\([-0-9. ,]+\)(?:\s+(?:translate|scale|rotate)\([-0-9. ,]+\))*$"),
      "d"=>Is(@"^[MmLlHhVvCcSsQqTtAaZz0-9., -]+$"),
      "role"=>v=="img","text-anchor"=>v is "start" or "middle" or "end",_=>false};
     if(!valid)return false;
    }
   }
   return true;
  }catch{return false;}
 }
 public static (int Minutes,int Remaining) Credits(int count)=>(count/4,count%4);
 public static string Mastery(int count,int correct)=>count<10?"Insufficient evidence":100d*correct/count<65?"Needs practice":100d*correct/count<80?"Developing":"Strong";
 public static double Weighted(IEnumerable<(string Subject,bool Correct)> attempts){
  var a=attempts.ToArray();double Accuracy(params string[] names){var group=a.Where(x=>names.Contains(x.Subject)).ToArray();return group.Length==0?0:group.Count(x=>x.Correct)/(double)group.Length;}
  return Math.Round(100*(.5*Accuracy(Subjects[0],Subjects[1])+.25*Accuracy(Subjects[2])+.25*Accuracy(Subjects[3])),2);
 }
 public static bool Expired(DateTimeOffset now,DateTimeOffset? deadline)=>deadline.HasValue&&now>=deadline.Value;
 public static (string[] Options,int Correct,int[] Orders) Randomize(Question q){var order=Enumerable.Range(0,q.Options.Length).ToArray();Random.Shared.Shuffle(order);return(order.Select(i=>q.Options[i]).ToArray(),Array.IndexOf(order,q.Correct),order);}
}
