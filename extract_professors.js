const fs = require('fs').promises;
const path = require('path');

async function extractProfessorNames(inputFilePath, outputFilePath = 'professor_names.json') {
    try {
        // Read the input JSON file
        console.log('Reading input file...');
        const data = await fs.readFile(inputFilePath, 'utf8');
        const courseData = JSON.parse(data);
        
        // Check if courses array exists
        if (!courseData.courses || !Array.isArray(courseData.courses)) {
            throw new Error('No courses array found in the input file');
        }
        
        console.log(`Found ${courseData.courses.length} courses`);
        
        // Extract unique professor names
        const professorNamesSet = new Set();
        let coursesWithProfessors = 0;
        let coursesWithoutProfessors = 0;
        
        courseData.courses.forEach(course => {
            if (course.professor && course.professor.name) {
                professorNamesSet.add(course.professor.name.trim());
                coursesWithProfessors++;
            } else {
                coursesWithoutProfessors++;
            }
        });
        
        // Convert Set to sorted Array
        const professorNames = Array.from(professorNamesSet).sort();
        
        // Create output object
        const output = {
            metadata: {
                extracted_at: new Date().toISOString(),
                source_file: path.basename(inputFilePath),
                total_courses_processed: courseData.courses.length,
                courses_with_professors: coursesWithProfessors,
                courses_without_professors: coursesWithoutProfessors,
                unique_professor_count: professorNames.length
            },
            professor_names: professorNames
        };
        
        // Write the output file
        await fs.writeFile(outputFilePath, JSON.stringify(output, null, 2), 'utf8');
        
        console.log(`\n✅ Extraction complete!`);
        console.log(`📊 Statistics:`);
        console.log(`   - Total courses: ${courseData.courses.length}`);
        console.log(`   - Courses with professors: ${coursesWithProfessors}`);
        console.log(`   - Courses without professors: ${coursesWithoutProfessors}`);
        console.log(`   - Unique professors found: ${professorNames.length}`);
        console.log(`📄 Output saved to: ${outputFilePath}`);
        
        // Display first few professor names as preview
        console.log(`\n👥 Sample professor names:`);
        professorNames.slice(0, 10).forEach((name, index) => {
            console.log(`   ${index + 1}. ${name}`);
        });
        if (professorNames.length > 10) {
            console.log(`   ... and ${professorNames.length - 10} more`);
        }
        
        return output;
        
    } catch (error) {
        console.error('❌ Error:', error.message);
        throw error;
    }
}

// Usage example
if (require.main === module) {
    const inputFile = process.argv[2] || 'Fall 2025_formatted.json';
    const outputFile = process.argv[3] || 'professor_names.json';
    
    extractProfessorNames(inputFile, outputFile)
        .then(() => {
            console.log('\n🎉 Script completed successfully!');
        })
        .catch(error => {
            console.error('\n💥 Script failed:', error.message);
            process.exit(1);
        });
}

module.exports = { extractProfessorNames };
