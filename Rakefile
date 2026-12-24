require 'rubygems'
require 'rake'

DOTFILE_SKIPLIST = %w[
  Brewfile
  Rakefile
  agents
  mac
  bin
  home
  hooks
  utils
  var
  config
  _site
  README.markdown
  LICENSE.md
  CODE_OF_CONDUCT.md
  CONTRIBUTING.md
  starship.toml
  functions_shell.sh
  functions_colors.sh
  functions_dev.sh
  functions_osx.sh
  functions_graphics.sh
  functions_colors_shell.zsh
  prompt.sh
  osx.zsh
  hgrc
  screenrc
  muttrc
  rvmrc
  powconfig
]

desc "Install the dotfiles as symlinks in $HOME directory"
task :install => 'dotfiles:install'
task :default => 'dotfiles:install'

def osname 
  system('
uname="$(uname -a)"
os=
arch=x86
case "$uname" in
  Linux\ *) os=linux ;;
  Darwin\ *) os=darwin ;;
  SunOS\ *) os=sunos ;;
esac
case "$uname" in
  *x86_64*) arch=x64 ;;
esac ')
end

namespace :dotfiles do
  task :install do
    replace_all = false
    Dir['*'].each do |file|
      next if DOTFILE_SKIPLIST.include? file

      if File.exist?(File.join(ENV['HOME'], ".#{file}"))
        if replace_all
          replace_link_file(file)
        else
          print "Overwrite ~/.#{file}? [ynaq] "
          case $stdin.gets.chomp
          when 'a'
            replace_all = true
            replace_link_file(file)
          when 'y'
            replace_link_file(file)
          when 'q'
            exit
          else
            puts "Skipping ~/.#{file}"
          end
        end
      else
        link_file(file)
      end 
    end

    system %Q{ln -sf "$PWD/tool-versions" "$PWD/.tool-versions"}

    #print "Reload ~/.bash_profile? [yn] "
    #if $stdin.gets.chomp == 'y'
      #system "source ~/.bash_profile"
      system "source ~/.zshrc"
    #end

    Rake::Task["hooks:install"].invoke

    system "git submodule init"
    system "git submodule sync"
    system "git submodule update"

    # Install starship prompt if not present
    unless system("command -v starship >/dev/null 2>&1")
      puts "  → Installing starship..."
      system "brew install starship"
    end

    Rake::Task["mac:setup"].invoke if osname.match(/darwin/) 
    
    system "source ~/.zshrc"
    Rake::Task["utils:asdf"].invoke
  end
end

namespace :hooks do
  desc "Install git hooks from hooks/ into .git/hooks/"
  task :install do
    hooks_dir = File.expand_path('../hooks', __FILE__)
    git_hooks_dir = File.expand_path('../.git/hooks', __FILE__)
    Dir["#{hooks_dir}/*"].each do |hook|
      dest = File.join(git_hooks_dir, File.basename(hook))
      FileUtils.cp(hook, dest)
      FileUtils.chmod(0755, dest)
      puts "Installed hook: #{File.basename(hook)}"
    end
  end
end

namespace :utils do
  desc 'setup asdf'
  task :asdf do
    system "bash -c '${ASDF_DATA_DIR:=$HOME/.asdf}/plugins/nodejs/bin/import-release-team-keyring'"
    toolset = File.readlines(File.expand_path('~/.tool-versions', __FILE__)).map(&:strip).map(&:split)
    toolset.map do |lang,_|
      system "asdf plugin-add #{lang}"
    end
    toolset.map do |lang,ver|
      puts "🧾 #{lang} #{ver} "
      system "asdf install #{lang} #{ver} "
    end
  end

  desc 'CLI utils that should be managed with Chef'
  task :install do
    Dir['utils/*'].each do |file|
      puts "\n Installing #{file.split('/').last}"
      system File.read(file)
    end
  end
end

namespace :mac do
  desc "Setup ZSH"
  task :setup_zsh do
    system File.expand_path('../mac/setup_zsh.sh', __FILE__).to_s
    system "ln -s ~/.dotfiles/zsh/themes/powerlevel10k ~/.oh-my-zsh/themes/powerlevel10k"
  end

  desc "install mac util configs"
  task :install_configs do
    # Symlink ~/.config → dotfiles config/ directory (XDG Base Directory)
    config_source = File.expand_path('../config', __FILE__)
    config_target = File.expand_path('~/.config')
    unless File.symlink?(config_target) && File.readlink(config_target) == config_source
      if File.directory?(config_target) && !File.symlink?(config_target)
        # Migrate existing ~/.config/ contents into repo config/ before symlinking
        puts "Migrating existing ~/.config/ into dotfiles repo..."
        Dir.glob("#{config_target}/**/*", File::FNM_DOTMATCH).each do |src|
          next if File.basename(src) == '.' || File.basename(src) == '..'
          next if File.directory?(src)
          rel = src.sub("#{config_target}/", '')
          dest = File.join(config_source, rel)
          unless File.exist?(dest)
            FileUtils.mkdir_p(File.dirname(dest))
            FileUtils.cp(src, dest, preserve: true)
            puts "  migrated: #{rel}"
          end
        end
        FileUtils.rm_rf(config_target)
      elsif File.symlink?(config_target)
        # Stale symlink pointing elsewhere — remove it
        File.delete(config_target)
      end
      system "ln -sf '#{config_source}' '#{config_target}'"
      puts "Linked ~/.config → #{config_source}"
    end

    # Set gh credential helper dynamically
    gh_path = `command -v gh`.strip
    unless gh_path.empty?
      system "git config --file '#{config_source}/git/config' credential.\"https://github.com\".helper ''"
      system "git config --file '#{config_source}/git/config' --add credential.\"https://github.com\".helper '!#{gh_path} auth git-credential'"
      system "git config --file '#{config_source}/git/config' credential.\"https://gist.github.com\".helper ''"
      system "git config --file '#{config_source}/git/config' --add credential.\"https://gist.github.com\".helper '!#{gh_path} auth git-credential'"
    end

    # Velja URL routing preferences
    # Sandboxed apps require defaults import (symlinks and cp are blocked by container protection).
    # Public rules live in mac/velja/; private rules (sensitive URLs) in ~/.config/velja/private-rules.json
    velja_source = File.expand_path('../mac/velja/com.sindresorhus.Velja.plist', __FILE__)
    velja_private = File.expand_path('~/.config/velja/private-rules.json')
    system "osascript -e 'tell application \"Velja\" to quit' 2>/dev/null"
    sleep 2
    system "plutil -convert xml1 -o /tmp/velja_prefs.plist '#{velja_source}'"
    if File.exist?(velja_private)
      system "ruby '#{File.expand_path('../mac/velja/merge_rules.rb', __FILE__)}' /tmp/velja_prefs.plist '#{velja_private}'"
    end
    system "defaults import com.sindresorhus.Velja /tmp/velja_prefs.plist"
    system "rm -f /tmp/velja_prefs.plist"
  end

  desc "export Velja preferences back to dotfiles repo (public rules only)"
  task :velja_backup do
    velja_dest = File.expand_path('../mac/velja/com.sindresorhus.Velja.plist', __FILE__)
    velja_private = File.expand_path('~/.config/velja/private-rules.json')
    system "defaults export com.sindresorhus.Velja '#{velja_dest}'"
    # Strip private rules from the exported plist so they don't end up in the public repo
    if File.exist?(velja_private)
      system "ruby '#{File.expand_path('../mac/velja/strip_private_rules.rb', __FILE__)}' '#{velja_dest}' '#{velja_private}'"
    end
  end

  desc "Set application handlers for OSX"
  task :app_handlers do
    system "duti -s io.brackets.appshell .md all"
    system "duti -s com.microsoft.VSCode .ts all"
    system "duti -s com.microsoft.VSCode .js all"
    system "duti -s com.microsoft.VSCode .json all"
    system "duti -s com.microsoft.VSCode .xml all"
    system "duti -s com.microsoft.VSCode .html all"
    system "duti -s com.microsoft.VSCode .css all"
    system "duti -s com.microsoft.VSCode .rb all"
    system "duti -s com.microsoft.VSCode .erb all"
    system "duti -s com.microsoft.VSCode . all"
    system "duti -s com.microsoft.VSCode .css all"
  end

  desc "Customize settings for Mac OS X"
  task :customize do
    system File.expand_path('../mac/customize.sh', __FILE__).to_s
  end

  desc "restore saved searches"
  task :saved_search_restore do
    lib_save_search_path = File.expand_path('~/Library/Saved\ Searches/')
    dotfiles_saved_search_path = File.expand_path('../mac/Saved\ Searches/')
    FileUtils.mkdir_p lib_save_search_path
    system "cp -f  #{dotfiles_saved_search_path}/* #{lib_save_search_path}"
  end

  desc "backup saved searches"
  task :saved_search_backup do
    lib_save_search_path = File.expand_path('~/Library/Saved\ Searches/')
    dotfiles_saved_search_path = File.expand_path('../mac/Saved\ Searches/')
    system "cp -f #{lib_save_search_path}/* #{dotfiles_saved_search_path}"
  end

  desc "Setup Mac OS X"
  task :setup do
    system File.expand_path('../mac/setup.sh', __FILE__).to_s
    Rake::Task["mac:install_configs"].invoke
    Rake::Task["mac:setup_zsh"].invoke
    puts "🔐  Remeber to setup GPG keys"
  end
end

def replace_link_file(file)
  system %Q{rm "$HOME/.#{file}"}
  link_file(file)
end

def link_file(file)
  puts "Linking ~/.#{file}"
  system %Q{ln -s "$PWD/#{file}" "$HOME/.#{file}"}
end
