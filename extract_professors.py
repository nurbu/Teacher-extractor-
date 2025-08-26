#!/usr/bin/env python3
"""
Professor Names Scraper
Extracts unique professor names from course JSON data
"""

import json
import sys
from datetime import datetime
from pathlib import Path


def extract_professor_names(input_file_path, output_file_path='professor_names.json'):
    """
    Extract unique professor names from course data JSON file
    
    Args:
        input_file_path (str): Path to input JSON file
        output_file_path (str): Path to output JSON file
    
    Returns:
        dict: Dictionary containing metadata and professor names
    """
    try:
        # Read the input JSON file
        print('Reading input file...')
        with open(input_file_path, 'r', encoding='utf-8') as f:
            course_data = json.load(f)
        
        # Check if courses array exists
        if 'courses' not in course_data or not isinstance(course_data['courses'], list):
            raise ValueError('No courses array found in the input file')
        
        print(f'Found {len(course_data["courses"])} courses')
        
        # Extract unique professor names
        professor_names_set = set()
        courses_with_professors = 0
        courses_without_professors = 0
        
        for course in course_data['courses']:
            if (course.get('professor') and 
                course['professor'].get('name')):
                professor_names_set.add(course['professor']['name'].strip())
                courses_with_professors += 1
            else:
                courses_without_professors += 1
        
        # Convert set to sorted list
        professor_names = sorted(list(professor_names_set))
        
        # Create output object
        output = {
            'metadata': {
                'extracted_at': datetime.now().isoformat(),
                'source_file': Path(input_file_path).name,
                'total_courses_processed': len(course_data['courses']),
                'courses_with_professors': courses_with_professors,
                'courses_without_professors': courses_without_professors,
                'unique_professor_count': len(professor_names)
            },
            'professor_names': professor_names
        }
        
        # Write the output file
        with open(output_file_path, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)
        
        print('\n✅ Extraction complete!')
        print('📊 Statistics:')
        print(f'   - Total courses: {len(course_data["courses"])}')
        print(f'   - Courses with professors: {courses_with_professors}')
        print(f'   - Courses without professors: {courses_without_professors}')
        print(f'   - Unique professors found: {len(professor_names)}')
        print(f'📄 Output saved to: {output_file_path}')
        
        # Display first few professor names as preview
        print('\n👥 Sample professor names:')
        for i, name in enumerate(professor_names[:10], 1):
            print(f'   {i}. {name}')
        if len(professor_names) > 10:
            print(f'   ... and {len(professor_names) - 10} more')
        
        return output
        
    except FileNotFoundError:
        print(f'❌ Error: File not found: {input_file_path}')
        raise
    except json.JSONDecodeError as e:
        print(f'❌ Error: Invalid JSON file: {e}')
        raise
    except Exception as e:
        print(f'❌ Error: {e}')
        raise


def main():
    """Main function to handle command line arguments"""
    input_file = sys.argv[1] if len(sys.argv) > 1 else 'Fall 2025_formatted.json'
    output_file = sys.argv[2] if len(sys.argv) > 2 else 'professor_names.json'
    
    try:
        extract_professor_names(input_file, output_file)
        print('\n🎉 Script completed successfully!')
    except Exception as e:
        print(f'\n💥 Script failed: {e}')
        sys.exit(1)


if __name__ == '__main__':
    main()
