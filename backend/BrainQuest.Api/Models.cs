using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;
using System.ComponentModel.DataAnnotations;
namespace BrainQuest.Api;
public class ParentUser : IdentityUser { }
public class ChildProfile {
 public Guid Id {get;set;} = Guid.NewGuid();
 public required string ParentId {get;set;}
 public ParentUser Parent {get;set;}=null!;
 [MaxLength(24)] public required string Nickname {get;set;}
 public DateOnly StartDate {get;set;}=DateOnly.FromDateTime(DateTime.UtcNow);
 public int ExtraMinutes {get;set;}
 public int DailyRedemptionLimit {get;set;}
}
public class Question {
 [Key,MaxLength(64)] public required string Id {get;set;}
 public required string Subject {get;set;}
 public required string Topic {get;set;}
 public required string Subtopic {get;set;}
 public required string Difficulty {get;set;}
 public string Type {get;set;}="multiple-choice";
 public required string Text {get;set;}
 public required string[] Options {get;set;}
 public int Correct {get;set;}
 public required string Explanation {get;set;}
 public string? Hint {get;set;}
 public int ExpectedSeconds {get;set;}=60;
 public string? Passage {get;set;}
 public string? PassageId {get;set;}
 public string? PassageTitle {get;set;}
 public string AnswerCheck {get;set;}="human_review_required";
 public string ReviewStatus {get;set;}="pending";
 public string? ReviewerId {get;set;}
 public DateTimeOffset? ReviewedAt {get;set;}
 public int? ReservedDay {get;set;}
 public int? ReservedSection {get;set;}
 public int? ReservedOrder {get;set;}
 public string? Diagram {get;set;}
 public string[]? OptionDiagrams {get;set;}
 public required string Source {get;set;}
 public required string Licence {get;set;}
 public string Validation {get;set;}="draft";
 public int Version {get;set;}=1;
 public DateTimeOffset CreatedAt {get;set;}=DateTimeOffset.UtcNow;
 public DateTimeOffset UpdatedAt {get;set;}=DateTimeOffset.UtcNow;
}
public class ExamTemplate {
 public Guid Id {get;set;}=Guid.NewGuid();
 public required string Name {get;set;}
 public required string ConfigurationJson {get;set;}
 public int Version {get;set;}=1;
}
public class Session {
 public Guid Id {get;set;}=Guid.NewGuid();
 public Guid ChildId {get;set;}
 public ChildProfile Child {get;set;}=null!;
 public string Mode {get;set;}="practice";
 public int? Day {get;set;}
 public int Section {get;set;}
 public DateTimeOffset StartedAt {get;set;}=DateTimeOffset.UtcNow;
 public DateTimeOffset? Deadline {get;set;}
 public DateTimeOffset? FinishedAt {get;set;}
 public required string SectionMinutesJson {get;set;}
 public List<SessionItem> Items {get;set;}=new();
}
public class SessionItem {
 public Guid Id {get;set;}=Guid.NewGuid();
 public Guid SessionId {get;set;}
 public Session Session {get;set;}=null!;
 public required string QuestionId {get;set;}
 public Question Question {get;set;}=null!;
 public int Section {get;set;}
 public int Position {get;set;}
 public required string QuestionSnapshotJson {get;set;}
 public required string[] Options {get;set;}
 public int CorrectIndex {get;set;}
 public int? Answer {get;set;}
 public DateTimeOffset? AnsweredAt {get;set;}
 public int Seconds {get;set;}
 public bool Flagged {get;set;}
 public bool TimedOut {get;set;}
 public bool Closed {get;set;}
}
public class Credit {
 public Guid ChildId {get;set;}
 public ChildProfile Child {get;set;}=null!;
 public required string QuestionId {get;set;}
 public Guid SessionId {get;set;}
 public DateTimeOffset EarnedAt {get;set;}=DateTimeOffset.UtcNow;
}
public class RewardTransaction {
 public Guid Id {get;set;}
 public Guid ChildId {get;set;}
 public ChildProfile Child {get;set;}=null!;
 public int Minutes {get;set;}
 public required string Kind {get;set;}
 public string? Note {get;set;}
 public DateTimeOffset CreatedAt {get;set;}=DateTimeOffset.UtcNow;
}
public class AuditEvent {
 public long Id {get;set;}
 public required string UserId {get;set;}
 public required string Action {get;set;}
 public required string Resource {get;set;}
 public DateTimeOffset At {get;set;}=DateTimeOffset.UtcNow;
}
public class QuestDb(DbContextOptions<QuestDb> options):IdentityDbContext<ParentUser>(options){
 public DbSet<ChildProfile> Children=>Set<ChildProfile>(); public DbSet<Question> Questions=>Set<Question>(); public DbSet<ExamTemplate> Templates=>Set<ExamTemplate>();
 public DbSet<Session> Sessions=>Set<Session>(); public DbSet<SessionItem> SessionItems=>Set<SessionItem>();public DbSet<Credit> Credits=>Set<Credit>(); public DbSet<RewardTransaction> Rewards=>Set<RewardTransaction>();public DbSet<AuditEvent> Audits=>Set<AuditEvent>();
 protected override void OnModelCreating(ModelBuilder b){base.OnModelCreating(b);b.Entity<Credit>().HasKey(c=>new {c.ChildId,c.QuestionId});b.Entity<SessionItem>().HasIndex(x=>new{x.SessionId,x.QuestionId}).IsUnique();b.Entity<Session>().HasIndex(x=>new{x.ChildId,x.FinishedAt});b.Entity<Question>().HasIndex(x=>new{x.Validation,x.Subject,x.Topic});b.Entity<Question>().HasIndex(x=>new{x.ReservedDay,x.ReservedSection,x.ReservedOrder}).IsUnique();b.Entity<RewardTransaction>().HasIndex(x=>new{x.ChildId,x.CreatedAt});b.Entity<ChildProfile>().HasIndex(x=>x.ParentId);b.Entity<SessionItem>().HasOne(x=>x.Question).WithMany().HasForeignKey(x=>x.QuestionId).OnDelete(DeleteBehavior.Restrict);}
}
public record ChildInput(string Nickname,DateOnly? StartDate,int ExtraMinutes=0,int DailyRedemptionLimit=0);
public record StartInput(string Mode,string? Subject,string? Topic,int Length=10,int? Day=null);
public record AnswerInput(Guid ItemId,int? Answer,bool Flagged,int Seconds=0);
public record RedemptionInput(Guid Id,int Minutes);
public record QuestionInput(string Id,string Subject,string Topic,string Subtopic,string Difficulty,string Question,string[] Options,int Correct,string Explanation,string? Hint,int ExpectedSeconds,string? Passage,string? Diagram,string[]? OptionDiagrams,string Source,string Licence,string? PassageId=null,string? PassageTitle=null,string AnswerCheck="human_review_required",int Version=1,int? ReservedDay=null,int? ReservedSection=null,int? ReservedOrder=null);
public record SectionSpec(string Subject,int Count,int Minutes,int Paper);
