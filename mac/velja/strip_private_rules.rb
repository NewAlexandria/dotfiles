#!/usr/bin/env ruby
# Strips private rules from an exported Velja plist before committing to the public repo.
# Usage: ruby strip_private_rules.rb <plist_path> <private_rules_json_path>
require 'json'

plist_path = ARGV[0]
private_json_path = ARGV[1]

private_rules = JSON.parse(File.read(private_json_path))
private_ids = private_rules.map { |r| JSON.parse(r)["id"] rescue nil }.compact
exit 0 if private_ids.empty?

# Velja also keeps a copy under rulesBackup. Filter both, or the backup is committed intact.
%w[rules rulesBackup].each do |key|
  current_rules_json = `plutil -extract #{key} json -o - '#{plist_path}' 2>/dev/null`
  next if current_rules_json.strip.empty?

  current_rules = JSON.parse(current_rules_json)
  filtered = current_rules.reject { |r| private_ids.include?(JSON.parse(r)["id"]) rescue false }
  next if filtered == current_rules

  system("plutil -replace #{key} -json '#{JSON.generate(filtered)}' '#{plist_path}'")
end
