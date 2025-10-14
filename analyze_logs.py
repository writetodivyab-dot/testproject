#!/usr/bin/env python3
"""
AI-Powered Jenkins Build Failure Analysis
Uses Google Gemini API to analyze build logs and provide human-readable insights
Test WFL Comment
"""

import sys
import os
import google.generativeai as genai

def analyze_jenkins_log(log_file_path, pr_number="N/A", pr_title="Direct Build", pr_author="N/A"):
    """
    Analyze Jenkins build logs using Google Gemini AI
    
    Args:
        log_file_path: Path to Jenkins log file
        pr_number: Pull Request number (if applicable)
        pr_title: Pull Request title
        pr_author: Pull Request author
    """
    
    print("\n" + "=" * 70)
    print("🤖 AI-POWERED BUILD FAILURE ANALYSIS")
    print("=" * 70)
    
    # Display build context
    print(f"\n📋 BUILD CONTEXT:")
    print(f"   Pull Request: #{pr_number}")
    print(f"   Title: {pr_title}")
    print(f"   Author: {pr_author}")
    print(f"   Log File: {log_file_path}")
    
    # Read Jenkins log file
    try:
        with open(log_file_path, 'r', encoding='utf-8', errors='ignore') as f:
            log_content = f.read()
        print(f"   Log Size: {len(log_content)} characters")
    except FileNotFoundError:
        print(f"\n❌ ERROR: Log file not found at {log_file_path}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: Could not read log file: {e}")
        sys.exit(1)
    
    # Configure Gemini API
    api_key = os.environ.get('GEMINI_API_KEY')
    
    if not api_key:
        print("\n⚠️  WARNING: GEMINI_API_KEY environment variable not set!")
        print("   Please set your API key in Jenkins credentials.")
        print("\n   For demo purposes, creating analysis file with log excerpt...")
        
        # Still create the file even without API key
        analysis_file = os.environ.get('ANALYSIS_OUTPUT_FILE')
        if not analysis_file:
            workspace = os.environ.get('WORKSPACE', '.')
            analysis_file = os.path.join(workspace, f'ai_analysis_pr_{pr_number}.txt')
        
        try:
            with open(analysis_file, 'w') as f:
                f.write(f"Build Failure Analysis (No AI - API Key Missing)\n")
                f.write(f"===================================================\n")
                f.write(f"PR #{pr_number}: {pr_title}\n")
                f.write(f"Author: {pr_author}\n")
                f.write(f"Timestamp: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 70 + "\n\n")
                f.write("LOG EXCERPT (Last 2000 characters):\n")
                f.write("-" * 70 + "\n")
                f.write(log_content[-2000:])
                f.write("\n" + "-" * 70 + "\n")
            print(f"✅ Analysis file created at: {analysis_file}")
        except Exception as e:
            print(f"❌ Failed to create file: {e}")
        
        return
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-pro')
        
        print("\n🔍 Sending logs to Gemini AI for analysis...")
        
        # Create detailed prompt for analysis
        prompt = f"""You are an expert DevOps engineer analyzing a Jenkins build failure for a Pull Request.

**Build Context:**
- PR Number: {pr_number}
- PR Title: {pr_title}
- Author: {pr_author}

**Your Task:**
Analyze the following Jenkins build log and provide a clear, actionable report for the developer.

**Please structure your response as follows:**

1. **🎯 ROOT CAUSE**
   - What exactly caused the build to fail?
   - Be specific about the error type and location

2. **🔧 IMMEDIATE FIX**
   - Step-by-step instructions to resolve this issue
   - Include specific commands or code changes if applicable

3. **💡 WHY THIS HAPPENED**
   - Explain the underlying reason for this failure
   - Help the developer understand the problem

4. **🛡️ PREVENTION**
   - How to prevent this issue in the future
   - Suggested improvements to code, tests, or CI/CD pipeline

5. **⚠️ SEVERITY**
   - Rate the severity: Critical / High / Medium / Low
   - Explain the impact on the project

Keep your response concise, developer-friendly, and actionable. Use emojis for better readability.

**BUILD LOG:**
{log_content[-4000:]}
"""
        
        # Generate AI analysis
        response = model.generate_content(prompt)
        
        print("\n" + "=" * 70)
        print("📊 GEMINI AI ANALYSIS RESULTS")
        print("=" * 70)
        print(response.text)
        print("=" * 70)
        
        # Save analysis to file for record keeping
        # Check if output file path is specified via environment variable
        analysis_file = os.environ.get('ANALYSIS_OUTPUT_FILE')
        
        if not analysis_file:
            # Fallback: Use workspace directory if available, otherwise current directory
            workspace = os.environ.get('WORKSPACE', '.')
            # Sanitize pr_number for filename (remove slashes and special chars)
            safe_pr_number = str(pr_number).replace('/', '_').replace('\\', '_').replace(' ', '_')
            analysis_file = os.path.join(workspace, f'ai_analysis_pr_{safe_pr_number}.txt')
        
        try:
            print(f"\n💾 Saving analysis to: {analysis_file}")
            
            # Ensure directory exists (handle case where filename has directory separators)
            analysis_dir = os.path.dirname(analysis_file)
            if analysis_dir and not os.path.exists(analysis_dir):
                print(f"   Creating directory: {analysis_dir}")
                os.makedirs(analysis_dir, exist_ok=True)
            
            with open(analysis_file, 'w') as f:
                f.write(f"AI Build Failure Analysis\n")
                f.write(f"========================\n")
                f.write(f"PR #{pr_number}: {pr_title}\n")
                f.write(f"Author: {pr_author}\n")
                f.write(f"Timestamp: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 70 + "\n\n")
                f.write(response.text)
            
            # Verify file was created
            if os.path.exists(analysis_file):
                file_size = os.path.getsize(analysis_file)
                print(f"✅ Analysis saved successfully!")
                print(f"   File: {analysis_file}")
                print(f"   Size: {file_size} bytes")
            else:
                print(f"⚠️  File creation reported success but file not found!")
                
        except Exception as e:
            print(f"\n❌ Could not save analysis file: {e}")
            print(f"   Attempted path: {analysis_file}")
            import traceback
            traceback.print_exc()
        
        # Save analysis to file for record keeping
        analysis_file = log_file_path.replace('.log', '_ai_analysis.txt')
        if analysis_file == log_file_path:  # If no .log extension
            analysis_file = log_file_path + '_ai_analysis.txt'
        
        try:
            with open(analysis_file, 'w') as f:
                f.write(f"AI Build Failure Analysis\n")
                f.write(f"========================\n")
                f.write(f"PR #{pr_number}: {pr_title}\n")
                f.write(f"Author: {pr_author}\n")
                f.write(f"Log File: {log_file_path}\n")
                f.write(f"Timestamp: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 70 + "\n\n")
                f.write(response.text)
            print(f"\n💾 Analysis saved to: {analysis_file}")
        except Exception as e:
            print(f"\n⚠️  Could not save analysis file: {e}")
        
    except Exception as e:
        print(f"\n❌ ERROR: Failed to analyze with Gemini API: {e}")
        print("\n📋 LOG EXCERPT (Last 2000 characters):")
        print("-" * 70)
        print(log_content[-2000:])
        print("-" * 70)
        sys.exit(1)
    
    print("\n✅ AI Analysis Complete!")
    print("=" * 70 + "\n")

def analyze_from_stdin(pr_number="N/A", pr_title="Direct Build", pr_author="N/A"):
    """
    Analyze logs passed via stdin
    
    Args:
        pr_number: Pull Request number
        pr_title: Pull Request title
        pr_author: Pull Request author
    """
    
    print("\n" + "=" * 70)
    print("🤖 AI-POWERED BUILD FAILURE ANALYSIS")
    print("=" * 70)
    
    # Display build context
    print(f"\n📋 BUILD CONTEXT:")
    print(f"   Pull Request: #{pr_number}")
    print(f"   Title: {pr_title}")
    print(f"   Author: {pr_author}")
    
    # Debug environment variables
    print(f"\n🔍 DEBUG INFO:")
    print(f"   WORKSPACE: {os.environ.get('WORKSPACE', 'NOT SET')}")
    print(f"   ANALYSIS_OUTPUT_FILE: {os.environ.get('ANALYSIS_OUTPUT_FILE', 'NOT SET')}")
    print(f"   GEMINI_API_KEY: {'SET' if os.environ.get('GEMINI_API_KEY') else 'NOT SET'}")
    
    # Read log content from stdin
    try:
        log_content = sys.stdin.read()
        print(f"   Log Size: {len(log_content)} characters")
        
        if len(log_content) < 50:
            print(f"   ⚠️  Warning: Log content is very short")
            print(f"   Content preview: {log_content[:200]}")
            
    except Exception as e:
        print(f"\n❌ ERROR: Could not read from stdin: {e}")
        sys.exit(1)
    
    if not log_content.strip():
        print("\n❌ ERROR: No log content received via stdin")
        sys.exit(1)
    
    # Configure Gemini API
    api_key = os.environ.get('GEMINI_API_KEY')
    
    if not api_key:
        print("\n⚠️  WARNING: GEMINI_API_KEY environment variable not set!")
        print("   Please set your API key in Jenkins credentials.")
        print("\n   For demo purposes, showing log excerpt:")
        print("\n" + "-" * 70)
        print(log_content[-2000:])  # Show last 2000 chars
        print("-" * 70)
        return
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-pro')
        
        print("\n🔍 Sending logs to Gemini AI for analysis...")
        
        # Create detailed prompt for analysis
        prompt = f"""You are an expert DevOps engineer analyzing a Jenkins build failure for a Pull Request.

**Build Context:**
- PR Number: {pr_number}
- PR Title: {pr_title}
- Author: {pr_author}

**Your Task:**
Analyze the following Jenkins build log and provide a clear, actionable report for the developer.

**Please structure your response as follows:**

1. **🎯 ROOT CAUSE**
   - What exactly caused the build to fail?
   - Be specific about the error type and location

2. **🔧 IMMEDIATE FIX**
   - Step-by-step instructions to resolve this issue
   - Include specific commands or code changes if applicable

3. **💡 WHY THIS HAPPENED**
   - Explain the underlying reason for this failure
   - Help the developer understand the problem

4. **🛡️ PREVENTION**
   - How to prevent this issue in the future
   - Suggested improvements to code, tests, or CI/CD pipeline

5. **⚠️ SEVERITY**
   - Rate the severity: Critical / High / Medium / Low
   - Explain the impact on the project

Keep your response concise, developer-friendly, and actionable. Use emojis for better readability.

**BUILD LOG:**
{log_content[-4000:]}
"""
        
        # Generate AI analysis
        response = model.generate_content(prompt)
        
        print("\n" + "=" * 70)
        print("📊 GEMINI AI ANALYSIS RESULTS")
        print("=" * 70)
        print(response.text)
        print("=" * 70)
        
        # SAVE THE FILE - This was missing!
        analysis_file = os.environ.get('ANALYSIS_OUTPUT_FILE')
        
        if not analysis_file:
            workspace = os.environ.get('WORKSPACE', '.')
            safe_pr_number = str(pr_number).replace('/', '_').replace('\\', '_').replace(' ', '_')
            analysis_file = os.path.join(workspace, f'ai_analysis_pr_{safe_pr_number}.txt')
        
        try:
            print(f"\n💾 Saving analysis to: {analysis_file}")
            
            # Ensure directory exists
            analysis_dir = os.path.dirname(analysis_file)
            if analysis_dir and not os.path.exists(analysis_dir):
                print(f"   Creating directory: {analysis_dir}")
                os.makedirs(analysis_dir, exist_ok=True)
            
            with open(analysis_file, 'w') as f:
                f.write(f"AI Build Failure Analysis\n")
                f.write(f"========================\n")
                f.write(f"PR #{pr_number}: {pr_title}\n")
                f.write(f"Author: {pr_author}\n")
                f.write(f"Timestamp: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 70 + "\n\n")
                f.write(response.text)
            
            # Verify file was created
            if os.path.exists(analysis_file):
                file_size = os.path.getsize(analysis_file)
                print(f"✅ Analysis saved successfully!")
                print(f"   File: {analysis_file}")
                print(f"   Size: {file_size} bytes")
            else:
                print(f"⚠️  File creation reported success but file not found!")
                
        except Exception as e:
            print(f"\n❌ Could not save analysis file: {e}")
            print(f"   Attempted path: {analysis_file}")
            import traceback
            traceback.print_exc()
        
    except Exception as e:
        print(f"\n❌ ERROR: Failed to analyze with Gemini API: {e}")
        print("\n📋 LOG EXCERPT (Last 2000 characters):")
        print("-" * 70)
        print(log_content[-2000:])
        print("-" * 70)
        sys.exit(1)
    
    print("\n✅ AI Analysis Complete!")
    print("=" * 70 + "\n")

def main():
    """Main entry point"""
    # Check if --stdin flag is present
    if '--stdin' in sys.argv:
        # Remove --stdin from args
        args = [arg for arg in sys.argv[1:] if arg != '--stdin']
        
        pr_number = args[0] if len(args) > 0 else "N/A"
        pr_title = args[1] if len(args) > 1 else "Direct Build"
        pr_author = args[2] if len(args) > 2 else "N/A"
        
        analyze_from_stdin(pr_number, pr_title, pr_author)
    else:
        # Original file-based approach
        if len(sys.argv) < 2:
            print("Usage: python3 analyze_logs.py <log_file_path> [pr_number] [pr_title] [pr_author]")
            print("   OR: python3 analyze_logs.py --stdin [pr_number] [pr_title] [pr_author]")
            sys.exit(1)
        
        log_file = sys.argv[1]
        pr_number = sys.argv[2] if len(sys.argv) > 2 else "N/A"
        pr_title = sys.argv[3] if len(sys.argv) > 3 else "Direct Build"
        pr_author = sys.argv[4] if len(sys.argv) > 4 else "N/A"
        
        analyze_jenkins_log(log_file, pr_number, pr_title, pr_author)

if __name__ == "__main__":
    main()