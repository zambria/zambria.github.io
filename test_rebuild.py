import rebuild_all
import inspect

print("Module file:", rebuild_all.__file__)
print("Module source file:", inspect.getsourcefile(rebuild_all))

# Check the build_chapter_html function source
src = inspect.getsource(rebuild_all.build_chapter_html)
if 'btn-voltar' in src and 'position: fixed' in src:
    print("❌ OLD CSS FOUND in source!")
else:
    print("✅ New source - no btn-voltar CSS in inline style")

# Check if the function exists
print("Function exists:", hasattr(rebuild_all, 'build_chapter_html'))