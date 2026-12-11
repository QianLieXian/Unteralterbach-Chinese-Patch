using System;
using System.IO;
using System.Security.Cryptography;

internal static class AndroidPatch
{
    private const string OriginalHash = "c2b8a9e2f84600a48c7bc32c51f3f95f749475235ab51a6e4ca95483b311b724";
    private const string OriginalName = "com.memento.krautzi-release.apk";
    private const string PatchedName = "com.memento.krautzi-release-zh-CN.apk";
    private const string PatchName = "Unteralterbach-Android-zh-CN.delta";

    private static int Main(string[] args)
    {
        string temporary = null;
        try
        {
            if (args.Length > 1)
                throw new ArgumentException("Usage: Apply-Android-Chinese.exe [original APK path]");

            string folder = AppDomain.CurrentDomain.BaseDirectory;
            string original = args.Length == 1 ? Path.GetFullPath(args[0]) : Path.Combine(folder, OriginalName);
            string output = Path.Combine(Path.GetDirectoryName(original), PatchedName);
            if (File.Exists(output))
                throw new IOException("The output APK already exists. Move it aside and run the patch again.");

            temporary = output + "." + Guid.NewGuid().ToString("N") + ".tmp";
            using (FileStream source = File.OpenRead(original))
            using (BinaryReader patch = new BinaryReader(File.OpenRead(Path.Combine(folder, PatchName))))
            using (FileStream target = new FileStream(temporary, FileMode.CreateNew, FileAccess.ReadWrite))
            {
                if (Hash(source) != OriginalHash)
                    throw new InvalidDataException("Select the unmodified 2.5 APK with the SHA-256 in the README.");
                Apply(source, patch, target);
                target.Position = 0;
                if (Hash(target) != ResultHash.Value)
                    throw new InvalidDataException("Patched APK SHA-256 does not match the release.");
            }
            File.Move(temporary, output);
            Console.WriteLine(output);
            return 0;
        }
        catch (Exception ex)
        {
            Console.Error.WriteLine(ex.Message);
            return 1;
        }
        finally
        {
            if (temporary != null && File.Exists(temporary))
                File.Delete(temporary);
            if (args.Length == 0 && !Console.IsInputRedirected)
            {
                Console.WriteLine("Press Enter to close.");
                Console.ReadLine();
            }
        }
    }

    private static void Apply(Stream source, BinaryReader patch, Stream target)
    {
        if (patch.ReadUInt32() != 0x31424155) // UAB1
            throw new InvalidDataException("Unrecognized patch file.");

        byte[] buffer = new byte[1024 * 1024];
        Stream commands = patch.BaseStream;
        while (commands.Position < commands.Length)
        {
            long offset = patch.ReadInt64();
            long length = patch.ReadInt64();
            Stream input = commands;
            if (offset >= 0)
            {
                source.Position = offset;
                input = source;
            }
            else if (offset != -1)
            {
                throw new InvalidDataException("Invalid patch offset.");
            }
            if (length <= 0 || length > input.Length - input.Position ||
                length > ResultHash.Length - target.Position)
                throw new InvalidDataException("Invalid patch length.");

            while (length > 0)
            {
                int count = input.Read(buffer, 0, (int)Math.Min(buffer.Length, length));
                if (count == 0)
                    throw new EndOfStreamException();
                target.Write(buffer, 0, count);
                length -= count;
            }
        }
    }

    private static string Hash(Stream content)
    {
        using (SHA256 sha = SHA256.Create())
            return BitConverter.ToString(sha.ComputeHash(content)).Replace("-", "").ToLowerInvariant();
    }
}
